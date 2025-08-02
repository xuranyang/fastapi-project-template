from sqlalchemy import Column, Integer, String, DateTime, func
from sqlalchemy.ext.declarative import declarative_base

"""
test库下的表
"""

# 定义基类
Base = declarative_base()


class Dept(Base):
    __tablename__ = 'dept'

    id = Column(Integer, primary_key=True)
    dept_name = Column(String, default='')
    create_time = Column(DateTime, default=func.now())
    update_time = Column(DateTime, default=func.now())
