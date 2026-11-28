from fastapi import FastAPI,HTTPException,status,Depends
from sqlalchemy.exc import SQLAlchemyError

from database_models import SessionLocal,Session,User as dbuser
from sqlalchemy import select
from schemas import New_user as new_user_data
app = FastAPI()
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/data")
async def data(db:Session=Depends(get_db)):
    users_dict=[]
    stmt=select(dbuser)
    return db.execute(stmt).mappings().all()

#function to get all gmail in db


#function to verify gmail
def verify_gmail(new_gmail:str,db:Session)-> bool:
    stmt=select(dbuser.id).where(dbuser.gmail==new_gmail)
    return db.scalars(stmt).all() is not None


@app.post("/add_users")
async def add_users(new_user:new_user_data,db:Session=Depends(get_db)):
    if verify_gmail(new_user.gmail,db):
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Gmail already exist")
    try:
        user=dbuser(name=new_user.name, gmail=new_user.gmail,password=new_user.password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return {"message":f"User created successfully added,id:{user.id}"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Database error:{e}")





