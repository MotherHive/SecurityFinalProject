import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL
from models.base import Base
from models.users import User
from models.products import Product
from models.orders import Order
from models.orders_items import OrderItem

load_dotenv()


def init_database():
    url = URL.create(
        "postgresql+psycopg",
        username=os.environ["PGUSER"],
        password=os.environ["PGPASSWORD"],
        host=os.environ["PGHOST"],
        port=int(os.environ["PGPORT"]),
        database=os.environ["PGDATABASE"],
    )
    engine = create_engine(url)
    Base.metadata.create_all(engine)
    engine.dispose()


if __name__ == "__main__":
    init_database()
