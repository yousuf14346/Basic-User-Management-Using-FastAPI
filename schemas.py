from pydantic import BaseModel, Field, field_validator, EmailStr, computed_field


class New_user(BaseModel):
    name : str=Field(...,description="User's name",min_length=1,max_length=40,examples=["Yousuf"])
    gmail:EmailStr=Field(...,description="Gmail's email address",examples=["yousuf@gmail.com"])
    password:str=Field(...,min_length=8,description="Enter your password",examples=["12345678"])

class Update_User(BaseModel):
    old_name:str=Field(...,description="User's name",min_length=1,max_length=40,examples=["Yousuf"])
    new_name:str=Field(default=old_name,description="name if you want to change else",min_length=1,max_length=40)
    old_gmail:EmailStr=Field(...,description="Old gmail address",examples=["yousuf@gmail.com"])
    new_gmail:EmailStr=Field(default=old_gmail,description="New gmail address",min_length=1,max_length=40)
    old_password:str=Field(...,description="Old password",min_length=8,max_length=40)
    new_password:str=Field(old_password,description="New password if want to change",min_length=8,max_length=40)

class Delete_user(BaseModel):
    gmail:EmailStr=Field(...,description="gmail address",min_length=1,max_length=40,examples=["yousuf@gmail.com"])
    password:str=Field(...,description="password",min_length=8,max_length=40,examples=["12345678"])