from sqlalchemy_demo.database import SessionLocal, engine
from sqlalchemy_demo.one_many.one_to_many import User, Item, Base


Base.metadata.create_all(bind=engine)
session=SessionLocal()
user=User(username="test")
item=Item(title="商品1", owner=user)
user.items.append(item)
session.add(user)
session.commit()
def select_data():
    user=session.query(User).first()
    print(user.items)
    # print(user.items[0].title)
    item=session.query(Item).first()
    print(item.owner.username)

if __name__ == '__main__':
    select_data()