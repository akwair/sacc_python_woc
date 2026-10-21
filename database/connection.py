"""数据库连接和会话管理"""
from pathlib import Path
from sqlmodel import create_engine, Session

# 数据库文件放在 awesome_project 目录下，便于持久化且避免路径依赖
_db_path = Path(__file__).resolve().parent.parent / "database.db"
sqlite_url = f"sqlite:///{_db_path}"
engine = create_engine(sqlite_url)


def get_session():
    """提供数据库会话的生成器"""
    with Session(engine) as session:
        yield session
