from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker
database_url="mysql+pymysql://root:password@localhost:3306/pythonauth"
engine=create_engine(database_url,echo=True)
class Base(DeclarativeBase):
    pass

