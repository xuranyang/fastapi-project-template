import socket

from pydantic import BaseSettings


class LocalDevSettings(BaseSettings):
    pass


class DevSettings(BaseSettings):
    pass


class ProdSettings(BaseSettings):
    pass
