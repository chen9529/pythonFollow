# 项目 3：LLM 网关服务

## 目标

把"调用大模型"这件事收拢到一个服务里：统一鉴权、统一错误码、统一日志、支持流式。业务方只调你的接口，不关心底层是哪家模型。

## 环境

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

打开 http://127.0.0.1:8000/docs 调试。

## 配置

复制 `.env.example` 为 `.env`（自己建），内容：

```
API_KEY=
BASE_URL=https://api.openai.com/v1
MODEL=gpt-4o-mini
```

`API_KEY` 为空时自动进入 mock 模式，全部接口都能跑，不用花钱。国内模型大多兼容这套格式，换 `BASE_URL` 和 `MODEL` 即可。

## 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | /health | 返回版本和当前模式 |
| GET | /usage | 累计调用次数与 token 估算 |
| POST | /chat | 单轮/多轮，返回完整结果 |
| POST | /chat/stream | SSE 流式返回 |

## 分版本推进

| 版本 | 内容 | 完成标志 |
|---|---|---|
| v0 | 骨架 + mock 可用 | `/docs` 里能调通 `/health` 和 `/chat` |
| v1 | 目录分层：`routers/`、`services/`、`schemas/` | 不再是单文件 |
| v2 | 接真实模型 + 超时 + 重试 + 错误码 | 断网时返回 504 而不是 500 |
| v3 | SSE 流式 | `curl` 能看到逐字输出 |
| v4 | 日志（密钥打码）、限流、简单缓存 | 同一问题 5 分钟内第二次命中缓存 |

## 验收清单

- 没有 API Key 也能完整演示
- 传空 `messages` 返回 422，不是 500
- 日志里搜不到完整密钥
- 能说清 `async def` 和普通 `def` 在这个服务里的区别与选择依据

## 对照 Spring Boot 理解

| Spring Boot | FastAPI |
|---|---|
| `@RestController` | `APIRouter` |
| `@GetMapping` | `@router.get` |
| `@RequestBody` + `@Valid` | Pydantic 模型自动校验 |
| `@Autowired` | `Depends()` |
| `application.yml` | `.env` + 环境变量 |
| `@ControllerAdvice` | `exception_handler` |
| Swagger（springdoc） | 内置 `/docs` |

## 提示

- 流式接口在 Nginx 后面要关掉缓冲，否则看起来"不流"
- 重试只对幂等操作做，别对"扣款"这种接口重试
- token 估算不用很准，按字符数除以 1.5～2 粗算即可，目的是看趋势