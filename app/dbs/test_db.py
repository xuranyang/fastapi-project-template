# 数据库设置
import contextlib

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

username, password, host, port, database = 'root', 'root00', '127.0.0.1', 3306, 'test'
engine = create_engine(
    f'mysql+pymysql://{username}:{password}@{host}:{port}/{database}',
    echo=True,
    pool_size=5,  # 连接池中保持的连接数
    max_overflow=10,  # 超出pool_size时允许的最大连接数
    pool_timeout=30,  # 获取连接的超时时间(秒)
    pool_recycle=3600,  # 连接回收时间(秒)
    pool_pre_ping=True,  # 执行前检查连接是否有效
    echo_pool=True  # 生产环境通常关闭
)

# 获取连接池状态
pool = engine.pool


def get_db_pool_info():
    print(f"[当前连接数]: {pool.checkedin()}")
    print(f"[使用中的连接数]: {pool.checkedout()}")
    print(f"[连接池大小]: {pool.size()}")


get_db_pool_info()

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


# 使用连接池的上下文管理器
def get_db_session():
    """
    with get_db_session() as session:
    """
    return SessionLocal()
