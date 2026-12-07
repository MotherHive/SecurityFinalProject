import os
from sqlalchemy import create_engine

auth_engine = create_engine(
    os.environ["AUTH_DATABASE_URL"]
)

warehouse_engine = create_engine(
    os.environ["WAREHOUSE_DATABASE_URL"]
)

admin_engine = create_engine(
    os.environ["ADMIN_DATABASE_URL"]
)

manager_engine = create_engine(
    os.environ["MANAGER_DATABASE_URL"]
)