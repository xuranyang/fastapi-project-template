from sys import prefix
from typing import TypedDict

from sqlalchemy import text

from app.dbs.test_db import get_db_session
from app.models.test_models import Dept
from app.services.base_service import BaseService


class UserInfo(TypedDict):
    name: str
    age: int


class DeptInfo(TypedDict):
    dept_name: str


class UserService(BaseService):
    async def get_user_info(self, user_id: int) -> UserInfo:
        self.logger.info("Get user info")
        return UserInfo(name=f"user_{user_id}", age=18)

    async def get_dept_info(self, dept_id: int) -> DeptInfo:
        self.logger.info("Get dept info")
        try:
            with get_db_session() as session:
                result = session.query(Dept).filter(Dept.id == dept_id).one()
                # result = session.execute(text(f"select dept_name from dept where id={dept_id}")).fetchone()
            return DeptInfo(dept_name=result.dept_name)
        except Exception as e:
            self.logger.error(f"[UserService]:get_dept_info({dept_id}) is error")
            raise e


user_service = UserService()
