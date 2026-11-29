from fastapi import FastAPI,HTTPException,status,Depends
from sqlalchemy.exc import SQLAlchemyError

from database_models import SessionLocal,Session,User as dbuser
from sqlalchemy import select
from schemas import New_user as new_user,Update_User as update_user,Delete_user as delete_user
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
    return db.scalar(stmt) is not None
#remember scalars return a object
#scalar return the first record or none


@app.post("/add_users")
async def add_users(new_user_data:new_user,db:Session=Depends(get_db)):
    if verify_gmail(new_user_data.gmail,db):
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Gmail already exist")
    try:
        user=dbuser(name=new_user_data.name, gmail=new_user_data.gmail,password=new_user_data.password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return {"message":f"User created successfully added,id:{user.id}"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Database error:{e}")

@app.put("/update_user")
async def update_user(update_user_data:update_user,db:Session=Depends(get_db)):
    stmt=select(dbuser).where(dbuser.gmail==update_user_data.old_gmail)
    user=db.scalars(stmt).first()
    #return first record or none
    if  user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
    else:
        #verifying password and then commiting the changes
        if user.password == update_user_data.old_password:
            user.name=update_user_data.new_name
            user.gmail=update_user_data.new_gmail
            user.password=update_user_data.new_password
            db.commit()
            return {"message":f"User Updated Successfully"}
        else:
            return HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Wrong password")

@app.delete("/delete_user")
async def delete_user(delete_user_data:delete_user,db=Depends(get_db)):
    stmt=select(dbuser).where(dbuser.gmail==delete_user_data.gmail)
    user=db.scalars(stmt).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
    else:
        if user.password == delete_user_data.password:
            db.delete(user)
            db.commit()
            return {"message":f"User Deleted Successfully"}
        else:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Wrong password")


