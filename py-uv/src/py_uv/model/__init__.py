from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from py_uv.framework import logger

# mysql://dev:dev@127.0.0.1:3306/language_learn
# mongodb://root:root@127.0.0.1:27017/language_learn?authSource=admin
# redis://:dev@127.0.0.1:6379

DATABASE_URL = "mysql+pymysql://dev:dev@127.0.0.1:3306/language_learn?charset=utf8mb4"
engin = create_engine(
    DATABASE_URL,
    echo=True,
    pool_size=10,
    max_overflow=20,
    pool_recycle=3600,
    pool_pre_ping=True,
)

db_session = sessionmaker(bind=engin)

from .base import *

def init_database() -> None:
    Base.metadata.create_all(engin, checkfirst=True)
    logger.info("数据库表创建成功")

logger.info("初始化数据库.....")
init_database()
    
__all__ = ["User"]