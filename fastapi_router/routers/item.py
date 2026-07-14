from fastapi import APIRouter

router=APIRouter(
    prefix="/items",
    tags=["商品管理"] #文档中归类为商品管理
)
#定义商品相关的路由
@router.get("/")
async def get_all_items():
    return {"message":"获取所有商品"}

@router.get("/{item_id}")
async def get_item(item_id:int):
    return {"message":f"获取ID为 {item_id} 的商品信息"}