"""配置文件"""
import os

# JWT 配置：从环境变量读取密钥，未设置时使用默认值
# 实际上我这里用的就是默认值
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "430-user-secret-key-change-in-production")
ALGORITHM = "HS256"
