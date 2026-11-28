from database import engine,Base
from datetime import datetime
from sqlalchemy.orm import sessionmaker,Mapped,mapped_column,Session
from sqlalchemy import INTEGER,VARCHAR,Column,DateTime,func
class User(Base):
    __tablename__ = 'users'
    id:Mapped[int]=mapped_column(INTEGER,primary_key=True,autoincrement=True,index=True)
    name:Mapped[str]=mapped_column(VARCHAR(50),nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    gmail: Mapped[str] = mapped_column(VARCHAR(50), nullable=False, unique=True)
    password:Mapped[str]=mapped_column(VARCHAR(50),nullable=False)
SessionLocal=sessionmaker(bind=engine)
Base.metadata.create_all(engine)