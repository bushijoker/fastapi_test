from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from sqlalchemy_demo.base import Base


class Department(Base):
    """部门模型（一对多：一个吧部门包含多个员工）"""
    __tablename__="departments"
    id=Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(50), nullable=False, unique=True)
    location = Column(String(100))

    employees = relationship(
        "Employee",
        back_populates="department",
        # 可选：级联删除（删除部门时自动删除下属员工，根据业务选择）
        # cascade="all, delete-orphan",
        # 可选：懒加载策略，优化查询性能
        lazy="selectin"
    )
class Employee(Base):
    """员工模型（多对一：一个部门包含多个员工）"""
    __tablename__="employees"

    id=Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(50), nullable=False)
    age = Column(Integer)
    hire_date = Column(Date)
    department_id = Column(Integer, ForeignKey("departments.id",ondelete="RESTRICT"), nullable=False)

    department = relationship(
        "Department",
        back_populates="employees",
        lazy="joined"#立即加载部门数据，减少查询次数
    )