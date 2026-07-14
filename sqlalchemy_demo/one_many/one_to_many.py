from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass
class User(Base):
    __tablename__ = "users"
    id=Column(Integer,primary_key=True)
    username=Column(String(50))

    # 一对多：用户拥有多个商品（通过 back_populates 与 Item.owner 双向关联）
    items=relationship(
        "Item",#关联目标模型
        back_populates="owner",#反向关联字段（Item中的owner）
        lazy="selectin", #加载方式：查询用户时同时加载商品
        cascade="save-update", #级联操作：当用户保存或更新时，关联的商品也保存或更新
    )
class Item(Base):
    __tablename__ = "items"
    id=Column(Integer,primary_key=True)
    title=Column(String(100))

    # 一对多：商品属于一个用户（通过 back_populates 与 User.items 双向关联）
    owner_id=Column(Integer,ForeignKey("users.id"))
    owner=relationship(
        "User",#关联目标模型
        back_populates="items",#反向关联字段（User中的items）
        lazy="selectin", #加载方式：查询商品时同时加载用户
    )