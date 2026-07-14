from datetime import date

from sqlalchemy import and_, or_, func
from sqlalchemy.orm import joinedload

from sqlalchemy_demo.base import Base
from sqlalchemy_demo.database import engine, SessionLocal
from sqlalchemy_demo.models import Employee,Department

def create_table():
    print("注册的表名：",Base.metadata.tables.keys())
    #创建所有模型对应的表
    Base.metadata.create_all(bind=engine)
    print("所有表创建完毕")


def insert_data():
    #获取数据库会话
    db=SessionLocal()
    try:
        # =========== 第一步：新增部门 =============
        new_dept = Department(
            name="研发部",
            location="武汉总部"
        )
        db.add(new_dept)
        db.commit()
        db.refresh(new_dept)  # 刷新对象，获取自增的id等字段
        # =========== 第二步：新增关联的员工 ===========
        # 员工1：关联上面创建的研发部
        emp1=Employee(
            name="张三",
            age=30,
            hire_date=date(2023,1,1),# 入职日期
            department_id=new_dept.id # 关联部门ID
        )
        emp2=Employee(
            name="李四",
            age=28,
            hire_date=date(2023,3,15),# 入职日期
            department_id=new_dept.id # 关联部门ID
        )
        db.add_all([emp1,emp2])
        db.commit()
        db.refresh(emp1)
        db.refresh(emp2)
        # ===================== 输出结果 =====================
        print(f"新增部门：ID={new_dept.id}，名称={new_dept.name}，位置={new_dept.location}")
        print(f"新增员工1：ID={emp1.id}，姓名={emp1.name}，年龄={emp1.age}，入职日期={emp1.hire_date}，部门ID={emp1.department_id}")
        print(f"新增员工2：ID={emp2.id}，姓名={emp2.name}，年龄={emp2.age}，入职日期={emp2.hire_date}，部门ID={emp2.department_id}")
        # 验证关联关系（通过 ORM 关联查询）
        print("\n【验证关联关系】")
        # 从员工查部门
        print(f"员工{emp1.name}的部门名称：{emp1.department.name}")
        # 从部门查员工
        dept_employees=new_dept.employees
        print(f"部门{new_dept.name}的员工列表：{[emp.name for emp in dept_employees]}")
    except Exception as e:
        db.rollback()
        print("新增失败：",e)
    finally:
        db.close()
def delete_data():
    session=SessionLocal()
    try:
        emp=session.query(Employee).filter(Employee.name=="李四").first()
        if emp:
            session.delete(emp)
            session.commit()
            print(f"删除员工：ID={emp.id}，姓名={emp.name}")
        else:
            print("未找到员工")
    except Exception as e:
        session.rollback()
        print("删除失败：",e)

def update_data():
    session=SessionLocal()
    try:
        emp=session.query(Employee).filter(Employee.name=="张三").first()
        if emp:
            emp.name="张三丰"
            emp.age=40
            session.commit()
            print(f"更新员工：ID={emp.id}，姓名={emp.name}")
        else:
            print("未找到员工")
    except Exception as e:
        session.rollback()
        print("更新失败：",e)
    finally:
        session.close()

def read_data():
    #获取会话
    session=SessionLocal()
    try:
        #=========按主键查询 get==========
        #查询 id=1的部门
        dept=session.get(Department,1)
        print(f"部门ID={dept.id}，名称={dept.name}，位置={dept.location}")
    except Exception as e:
        print("查询失败：",e)
    finally:
        session.close()
    #=========过滤（filter）查询==========
    #查询研发部的所有员工
    rd_employee=session.query(Employee).filter(Employee.department_id==1).all()
    print("研发部员工：",[emp.name for emp in rd_employee])
    #=========查询年龄>30的员工==========
    old_employee=session.query(Employee).filter(Employee.age>30).all()
    print("年龄>30的员工：",[emp.name for emp in old_employee])
    #======逻辑运算（and_/or_）=======
    and_emp=session.query(Employee).filter(and_(Employee.age.between(30,40),Employee.department_id==1)).first()
    print(f"年龄在20-30岁，部门为1的员工：ID={and_emp.id}，姓名={and_emp.name}")
    or_emp=session.query(Employee).filter(or_(Employee.age>30,Employee.department_id==1)).all()
    print("年龄>30岁或部门为1的员工：",[emp.name for emp in or_emp])
    #========表连接（join）查询========
    result=session.query(Employee,Department).join(Department,Employee.department_id==Department.id).all()
    for emp,dept in result:
        print(f"员工ID={emp.id}，员工姓名={emp.name}，部门ID={dept.id}，部门名称={dept.name}")
    #=======预加载关联数据（joinedload）(相当于左外连接)查询=======
    #加载员工时同时加载部门信息
    employees=session.query(Employee).options(
        joinedload(Employee.department)#预加载关联的部门数据
    ).all()
    #直接访问关联数据，不会触发新查询
    for emp in employees:
        print(f"{emp.name}的部门：{emp.department.name}")
    #子查询（subquery）
    #子查询：统计每个部门的员工数，再查询员工数>0的部门
    # 步骤1：创建子查询（统计部门员工数）
    dept_emp_count=session.query(
        Employee.department_id,
        func.count(Employee.id).label("count")#创建别名
    ).group_by(Employee.department_id).subquery()#转换为子查询
    # 步骤2：主查询（关联子查询结果）
    depts=session.query(Department).join(dept_emp_count,Department.id==dept_emp_count.c.department_id
                                         ).filter(dept_emp_count.c.count>0).all()
    print("有员工的部门：",[dept.name for dept in depts])
if __name__ == '__main__':
    # create_table()
    # insert_data()
    # delete_data()
    # update_data()
    read_data()