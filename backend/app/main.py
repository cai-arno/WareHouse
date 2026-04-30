"""
FastAPI 入口文件
伴学网后端服务
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.router import router as api_v1_router

app = FastAPI(
    title="伴学网 API",
    description="伴学网后端 API 服务",
    version="0.1.0",
)

# CORS 配置（开发环境允许所有来源）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册 v1 路由
app.include_router(api_v1_router, prefix="/api/v1", tags=["v1"])


@app.get("/")
def root():
    return {"message": "伴学网 API", "version": "0.1.0"}


@app.get("/health")
def health():
    return {"status": "ok"}
