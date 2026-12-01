from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import (
    Column, Integer, String
)
from py_uv.model import db_session

class Base(DeclarativeBase):
    pass

class User(Base):
    """用户表"""
    __tablename__ = "user"
    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    email = Column(String(255))
    password = Column(String(255))
    
    def __repr__(self) -> str:
        return f"<User(id={self.id}, name={self.name}, email={self.email})>"
    
    @staticmethod
    def create_user(name: str, email: str, password: str) -> None:
        with db_session() as session:
            user = User(name=name, email=email, password=password)
            session.add(user)
            session.commit()
            return user