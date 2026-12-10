# -*- coding: utf-8 -*-
"""Pydantic 数据模型：请求与响应的结构定义"""
from pydantic import BaseModel, Field
from typing import Literal


class Message(BaseModel):
    role: Literal['system', 'user', 'assistant'] = Field(description='角色')
    content: str = Field(min_length=1, description='消息内容，不能为空')


class ChatRequest(BaseModel):
    messages: list[Message] = Field(min_length=1, description='对话历史，至少一条')
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=1024, ge=1, le=8192)


class ChatResponse(BaseModel):
    reply: str
    model: str
    mode: str
    elapsed_ms: int


class HealthResponse(BaseModel):
    status: str
    version: str
    mode: str


class UsageResponse(BaseModel):
    calls: int
    prompt_tokens_est: int
    completion_tokens_est: int


class ErrorResponse(BaseModel):
    code: str
    message: str