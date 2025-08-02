import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import socket
import uvicorn
from dotenv import load_dotenv

from app.routers import user


def get_variable_name(variable):
    """
    获取变量名
    """
    for k, v in loc.items():
        if loc[k] is variable:
            return k


load_dotenv()
loc = locals()
app = FastAPI()

router_prefix = os.getenv("BASE_API", default="/api/v0")

app.include_router(user.router, prefix=router_prefix)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    # allow_origins=origins,
    # allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

if __name__ == "__main__":
    file_name = os.path.basename(__file__).replace('.py', '')
    var_name = get_variable_name(app)
    host_name = socket.gethostbyname(socket.gethostname())
    uvicorn.run(
        app=f'{file_name}:{var_name}',
        host=host_name,
        port=int(os.getenv("APP_PORT", default=8888)),
        reload=True
    )
