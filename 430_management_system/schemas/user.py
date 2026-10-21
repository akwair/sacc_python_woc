from pydantic import BaseModel,Field,field_validator
from datetime import datetime
from typing import Optional
import re

class UserBase(BaseModel):
    username: str
    email: str
    user_type: str

class UserCreate(UserBase):
    password: str = Field(..., min_length=6, max_length=100)

class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[str] = Field(None, description="邮箱")
    password: Optional[str] = Field(None, min_length=6, max_length=100)
    user_type: Optional[str] = None

class UserOut(UserBase):
    id: int
    id_delete: bool
    create_time: datetime
    update_time: datetime

    class Config:
        from_attributes = True   # 允许从 Tortoise 模型转换

class RegisterDTO(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, description="用户名,长度3-50")
    email: str = Field(..., description="邮箱")
    password: str = Field(..., min_length=6, max_length=100, description="密码,长度6-100")

    @field_validator('email')
    def validate_email(cls, v):
        if not re.match(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$', v):
            raise ValueError('无效的邮箱格式')
        return v

class BaseResponseUser(BaseModel):
    code: int
    message: str
    data: Optional[UserOut] = None

class LoginDTO(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6, max_length=100)

class LoginVO(BaseModel):
    token: str

class BaseResponseLoginVO(BaseModel):
    code: int
    message: str
    data: LoginVO