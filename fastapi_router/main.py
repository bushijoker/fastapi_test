from fastapi import FastAPI

from fastapi_router.routers import user,item

app=FastAPI()

#挂载用户路由：所有 /users 开头的请求由 user.router 处理
app.include_router(user.router)

#挂载物品路由：所有 /items 开头的请求由 item.router 处理
app.include_router(item.router)

#主应用自身也可以定义路由
@app.get("/")
async def root():
    return {"message": "欢迎访问主页面"}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(
        app="main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )