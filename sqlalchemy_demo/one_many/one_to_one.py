from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass
class User(Base):
    __tablename__ = "users"
    id=Column(Integer,primary_key=True)
    username=Column(String(50))

    # 一对一：用户对应一个资料（uselist=False 表示非集合）
    items=relationship(
        "Profile",#关联目标模型
        back_populates="user",#反向关联字段（Item中的owner）
        uselist=False,# 关键：关联结果为单个对象（非列表）
        cascade="all,delete-orphan", # 删除用户时删除资料
    )
class Profile(Base):
    __tablename__ = "profiles"
    id=Column(Integer,primary_key=True)
    bio=Column(String(200))
    user_id=Column(Integer,ForeignKey("users.id"),unique=True)

    user=relationship(
        "User",#关联目标模型
        back_populates="profile"
    )