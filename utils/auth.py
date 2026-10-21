"""认证相关工具函数"""
import jwt
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated
from fastapi import Depends
from config import SECRET_KEY, ALGORITHM

# 供 Swagger UI 授权使用：点击 Authorize 那个小锁图标后可用 Bearer Token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")

#这个函数在用户登录时调用
def create_token(user_id: int, username: str) -> str:
    """创建JWT token"""
    return jwt.encode(
        {"sub": username, "user_id": user_id},
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

#这个函数在预约增删改查里调用
def get_current_user_username(
    token: Annotated[str, Depends(oauth2_scheme)],
) -> str:
    """从 Bearer Token 解析出当前用户名，否则 401(Swagger UI 可通过 Authorize 填入 token)"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        sub = payload.get("sub")
        if not sub:
            raise HTTPException(status_code=401, detail="无效的 token")
        return sub
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="无效的 token")
