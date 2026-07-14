from fastapi import FastAPI, HTTPException
from fastapi.params import Depends
from sqlalchemy.orm import Session
import uvicorn
from sqlalchemy_demo.database import SessionLocal
from sqlalchemy_demo.models import Department

app=FastAPI()
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

#部门相关接口
@app.post("/departments/")
def create_department(name:str,location:str,db:Session=Depends(get_db)):
    db_department=Department(name=name,location=location)
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    return db_department
#查询部门
@app.get("/departments/")
def read_departments(db:Session=Depends(get_db)):
    return db.query(Department).all()

@app.get("/departments/{department_id}")
def read_department(department_id:int,db:Session=Depends(get_db)):
    department = db.query(Department).filter(Department.id==department_id).first()
    if not department:
        raise HTTPException(status_code=404,detail="部门不存在")
    return department
if __name__ == '__main__':
    uvicorn.run(
        app="fastapi_sqlalchemy:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )