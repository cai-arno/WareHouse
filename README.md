# 伴学网

学生伴学平台，支持题目练习、成就系统、家长监管。

## 技术栈

- **前端**：React 18 + Vite + TypeScript + Ant Design + TailwindCSS + Zustand
- **后端**：FastAPI + SQLModel + Alembic + PostgreSQL + Redis

## 快速启动

### 1. 启动数据库（Docker）

```bash
docker-compose up -d
```

### 2. 后端

```bash
cd backend
cp .env.example .env
uv venv .venv && source .venv/bin/activate && pip install -e .
uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
```

### 3. 前端

```bash
cd frontend
npm install
npm run dev
```

## 目录结构

```
伴学网/
├── backend/          # FastAPI 后端
│   ├── app/
│   │   ├── models/  # SQLModel 模型
│   │   ├── schemas/ # Pydantic 模型
│   │   └── api/v1/  # API 路由
│   ├── alembic/     # 数据库迁移
│   └── pyproject.toml
├── frontend/         # React 前端
│   ├── src/
│   │   ├── api/     # axios 封装
│   │   ├── pages/   # 页面组件
│   │   ├── stores/  # Zustand store
│   │   └── router/  # 路由配置
│   └── package.json
└── docker-compose.yml
```

## API 文档

启动后端后访问：http://localhost:8080/docs

## 规范

- Python 代码风格：black（line-length=88）
- TypeScript 代码风格：prettier
- Commit 规范：Conventional Commits
