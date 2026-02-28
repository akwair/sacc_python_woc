from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from tortoise import Tortoise
from config import TORTOISE_ORM
from routers import users, appointments
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from core.limiter import limiter

@asynccontextmanager
async def lifespan(app: FastAPI):
    await Tortoise.init(config=TORTOISE_ORM)
    yield
    await Tortoise.close_connections()

# 创建 FastAPI 应用
app = FastAPI(
    title="430管理系统",
    description="基于 FastAPI + Tortoise-ORM 的430管理系统",
    version="1.0.0",
    lifespan=lifespan,
)

# 将限流器挂载到 app.state,方便需要时获取
app.state.limiter = limiter

async def custom_rate_limit_exceeded_handler(request, exc):
    raise JSONResponse(
        status_code=429,
        content={"code": 429, "message": "请求过于频繁，请稍后再试！","data": None},
    )

app.add_exception_handler(RateLimitExceeded, custom_rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(users.router)
app.include_router(appointments.router)

@app.get("/")
async def root():
    return {"message": "430管理系统 API 已启动，请访问 /docs 查看接口文档"}