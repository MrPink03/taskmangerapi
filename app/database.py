#database connection data
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

Database_URL = "postgresql+psycopg://pinkserver:YourNewPassword123@127.0.0.1:5432/fastapi_dev"
engine = create_engine(Database_URL)
sessionLoocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
def get_db():
    db = sessionLoocal()
    try:
        yield db
    finally:
        db.close()

class Base(DeclarativeBase):
    pass