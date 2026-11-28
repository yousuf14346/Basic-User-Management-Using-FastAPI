from pydantic import BaseModel, Field, field_validator, EmailStr, computed_field


class New_user(BaseModel):
    name : str=Field(...,description="User's name",min_length=1,max_length=40,examples=["Yousuf"])
    gmail:EmailStr=Field(...,description="Gmail's email address",examples=["yousuf@gmail.com"])
    password:str=Field(...,min_length=8,description="Enter your password",examples=["12345678"])


