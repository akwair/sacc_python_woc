"""用户相关模型定义"""
from datetime import datetime
from pydantic import BaseModel, EmailStr
from sqlmodel import Field, SQLModel

# ============== 数据库表（SQLModel） ==============

class User(SQLModel, table=True):
    """用户表"""
    __tablename__ = "user"

    id: int | None = Field(default=None, primary_key=True)#虽然不填就是默认值，但是数据库会自动生成id，因为这是主键
    username: str = Field(index=True)
    email: str = Field(index=True)
    password: str
    user_type: str = Field(default="users", alias="userType")
    create_time: datetime = Field(default_factory=datetime.now)
    update_time: datetime = Field(default_factory=datetime.now)
    id_delete: bool = Field(default=False, alias="idDelete")

    model_config = {"populate_by_name": True}

# ============== 用户相关 Pydantic ==============

#用户注册的输入参数
class UserRegisterCreate(BaseModel): 
    username: str
    password: str
    email: EmailStr

#用户注册输出参数中的一个模块
class UserData(BaseModel):
    id: int
    username: str
    email: str
    password: str
    userType: str = "users"
    createTime: str
    updateTime: str
    idDelete: bool = False

#用户注册的输出参数
class RegisterResponse(BaseModel):
    code: int = 200
    data: UserData
    message: str = "注册成功"

#用户登录的输出参数中的一个模块
class LoginVO(BaseModel):
    token: str

#用户登录的输出参数，虽然后面两个字段在api文档里没有，但是为了安全验证还是加上吧
class LoginResponse(BaseModel):
    code: int = 200
    data: LoginVO
    message: str = "登录成功"
    access_token: str = ""  # OAuth2 标准字段，供 Swagger UI 自动带 token
    token_type: str = "bearer"