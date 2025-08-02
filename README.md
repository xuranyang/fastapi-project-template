### 手动创建
```bash
uv init -p 3.12 fastapi_project
cd fastapi_project

# 安装依赖
uv add fastapi
uv add uvicorn
uv add python-dotenv
uv add sqlalchemy
uv add pymysql
```

### 自动安装依赖
```bash
# git clone ...
uv sync
```
