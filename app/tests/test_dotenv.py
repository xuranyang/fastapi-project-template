from dotenv import load_dotenv
import os

load_dotenv()
port: str = os.getenv("APP_PORT", default=8888)
print(port)


# import socket
# print(socket.gethostname())