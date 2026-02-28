from fastapi import APIRouter, HTTPException,Request
from core.limiter import limiter
from passlib.context import CryptContext
from models.user import User
from schemas.user import (
    RegisterDTO,
    LoginDTO,
    LoginVO,
    BaseResponseLoginVO,
    BaseResponseUser,
    UserOut,
)

router = APIRouter(prefix="/users", tags=["用户管理"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

#注册接口
@router.post("/register", response_model=BaseResponseUser)
@limiter.limit("5/minute")
async def register(request: Request, data: RegisterDTO):
    """
    用户注册
    - **username**: 用户名
    - **password**: 密码
    - **email**: 邮箱
    """
    # 检查用户名或邮箱是否已存在
    existing = await User.filter(
        (User.username == data.username) | (User.email == data.email)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="用户名或邮箱已存在")

    # 密码哈希
    hashed_password = pwd_context.hash(data.password)

    # 创建用户
    user = await User.create(
        username=data.username,
        email=data.email,
        password=hashed_password,
        user_type="users",
        id_delete=False
    )

    return BaseResponseUser(
        code=200,
        message="注册成功",
        data=await UserOut.from_tortoise_orm(user)
    )
# 登录接口
@router.post("/login", response_model=BaseResponseLoginVO)
@limiter.limit("10/minute")
async def login(request: Request, data: LoginDTO):
    """
    用户登录
    - **username**: 用户名
    - **password**: 密码（明文）
    """
    # 查找用户
    user = await User.get_or_none(username=data.username)
    if not user:
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    
    # 验证密码
    if not pwd_context.verify(data.password, user.password):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    
    # 生成令牌（这里使用简单的字符串模拟，实际应用中应使用 JWT 或其他安全方案）
    token = f"fake-token-{user.id}"
    
    return BaseResponseLoginVO(
        code=200,
        message="登录成功",
        data=LoginVO(token=token)
    )
