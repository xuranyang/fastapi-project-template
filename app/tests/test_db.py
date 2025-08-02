# 数据库设置
import contextlib

from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from app.models.test_models import Dept

# 定义基类
Base = declarative_base()

username, password, host, port, database = 'root', 'root00', '127.0.0.1', 3306, 'test'
engine = create_engine(f'mysql+pymysql://{username}:{password}@{host}:{port}/{database}', echo=True)
Session = sessionmaker(bind=engine)
# session = Session()  # with Session() as session:
# # CRUD ......
# session.close()

# with Session() as session:
#     session.add(Dept(id=3, dept_name='IT'))
#     session.commit()

with Session() as session:
    # 读取数据
    print("============== 所有用户 ==============")
    for dept in session.query(Dept).all():
        print(dept.id, dept.dept_name, dept.create_time, dept.update_time)

# 非连接池时使用
# 创建上下文管理器，方便获取和释放会话
@contextlib.contextmanager
def get_db_session():
    session = Session()
    try:
        yield session
        session.commit()
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()


with get_db_session() as session:
    result = session.execute(text('select id,dept_name from test.dept')).fetchall()
print(result)
