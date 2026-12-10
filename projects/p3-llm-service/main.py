# -*- coding: utf-8 -*-
"""
项目 3：LLM 网关服务（FastAPI）

当前进度：v0 —— /health 与 mock 模式的 /chat 可用。
按 README 的 v1 → v4 顺序补齐其余能力。

启动：
    python -m uvicorn main:app --reload
文档：
    http://127.0.0.1:8000/docs
"""
import asyncio
import os
import time

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse

from models import (ChatRequest, ChatResponse, ErrorResponse,
                    HealthResponse, UsageResponse)

load_dotenv()

VERSION = '0.1.0'
API_KEY = os.getenv('API_KEY', '')
BASE_URL = os.getenv('BASE_URL', 'https://api.openai.com/v1')
MODEL = os.getenv('MODEL', 'gpt-4o-mini')
MODE = 'real' if API_KEY else 'mock'

app = FastAPI(title='LLM Gateway', version=VERSION)

# 简单的进程内计数（重启即清零，够用）
usage = {'calls': 0, 'prompt_tokens_est': 0, 'completion_tokens_est': 0}


def mask_key(key: str) -> str:
    """日志里不能出现完整密钥"""
    if not key:
        return '<empty>'
    return key[:4] + '****' + key[-4:] if len(key) > 8 else '****'


@app.get('/health', response_model=HealthResponse)
async def health():
    return HealthResponse(status='ok', version=VERSION, mode=MODE)


@app.get('/usage', response_model=UsageResponse)
async def get_usage():
    return UsageResponse(**usage)


@app.post('/chat', response_model=ChatResponse, responses={504: {'model': ErrorResponse}})
async def chat(req: ChatRequest):
    """
    TODO v2：把 mock 换成真实调用。
    要求：
      1. 用 httpx.AsyncClient 请求 {BASE_URL}/chat/completions
      2. 超时 30 秒，失败重试 2 次，间隔递增（1s、2s）
      3. 超时统一返回 504，鉴权失败返回 401
      4. 不要在日志或响应里泄露 API_KEY
    """
    start = time.perf_counter()
    usage['calls'] += 1
    usage['prompt_tokens_est'] += sum(len(m.content) for m in req.messages)

    if MODE == 'mock':
        await asyncio.sleep(0.2)                      # 模拟网络延迟
        last = req.messages[-1].content
        reply = f'[mock] 我收到了你的消息：{last}'
    else:
        reply = await call_model(req)                  # 见下方 TODO

    usage['completion_tokens_est'] += len(reply)
    return ChatResponse(
        reply=reply,
        model=MODEL if MODE == 'real' else 'mock-model',
        mode=MODE,
        elapsed_ms=int((time.perf_counter() - start) * 1000),
    )


async def call_model(req: ChatRequest) -> str:
    """
    TODO v2：真实调用。参考实现思路（自己补全）：

        headers = {'Authorization': f'Bearer {API_KEY}'}
        payload = {'model': MODEL,
                   'messages': [m.model_dump() for m in req.messages],
                   'temperature': req.temperature,
                   'max_tokens': req.max_tokens}
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(f'{BASE_URL}/chat/completions',
                                     json=payload, headers=headers)
        ...
    """
    raise HTTPException(status_code=501, detail='真实调用尚未实现')


async def fake_stream(text: str):
    """把文本切片，模拟逐字返回"""
    for ch in text:
        yield ch
        await asyncio.sleep(0.02)


@app.post('/chat/stream')
async def chat_stream(req: ChatRequest):
    """
    TODO v3：SSE 流式返回。
    要求：
      1. Content-Type: text/event-stream
      2. 每段格式为 b'data: {内容}\\n\\n'，结束时 b'data: [DONE]\\n\\n'
      3. mock 模式用 fake_stream，真实模式解析上游的流式 chunk
    """
    last = req.messages[-1].content
    text = f'[mock] 流式回答：{last}'
    return StreamingResponse(fake_stream(text), media_type='text/event-stream')


if __name__ == '__main__':
    import uvicorn
    print(f'当前模式：{MODE}，密钥：{mask_key(API_KEY)}')
    uvicorn.run('main:app', host='127.0.0.1', port=8000, reload=True)