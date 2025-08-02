from app.logs.log import logger


class BaseService:
    def __init__(self):
        self.logger = logger
