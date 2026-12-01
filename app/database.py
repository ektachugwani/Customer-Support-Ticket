import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://support_user:support_password@localhost:5432/support_tickets",
)
#pool_pre_ping => SQLAlchemy maintains a connection pool instead of creating a completely new database connection for every request.

engine = create_engine(DATABASE_URL, pool_pre_ping= True)
sessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

