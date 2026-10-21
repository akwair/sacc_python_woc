"""用户数据库操作（增删改查）"""
from sqlmodel import Session, select
from pwdlib import PasswordHash
from models.user_models import User, UserRegisterCreate

_password_hash = PasswordHash.recommended()

def check_username_exists(db: Session, username: str) -> bool:
    """查询数据库是否存在同名用户"""
    stmt = select(User).where(User.username == username)
    return db.exec(stmt).first() is not None

def create_user_in_db(db: Session, user_in: UserRegisterCreate) -> User:
    """执行数据库写入操作，返回 User 实例（密码已哈希）"""
    hashed = _password_hash.hash(user_in.password)
    user = User(
        username=user_in.username,
        email=user_in.email,
        password=hashed,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_username(db: Session, username: str) -> User | None:
    """根据用户名查询用户"""
    stmt = select(User).where(User.username == username)
    return db.exec(stmt).first()

def verify_password(plain: str, hashed: str) -> bool:
    """验证密码是否与哈希匹配"""
    return _password_hash.verify(plain, hashed)