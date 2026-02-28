import os

# 阿里云百炼API Key（已在环境变量中设置）
DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY")
if not DASHSCOPE_API_KEY:
    raise ValueError("请设置环境变量 DASHSCOPE_API_KEY")

# 模型配置
LLM_MODEL = "qwen-max"
EMBEDDING_MODEL = "text-embedding-v4"  # 阿里云百炼嵌入模型

# 向量数据库路径
CHROMA_DB_DIR = "./chroma_db"
COLLECTION_NAME = "documents"

# 上传文件存储路径
UPLOAD_DIR = "./uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# 天气API配置（可选，使用wttr.in无需key）
WEATHER_API_URL = "https://wttr.in/{}?format=%C+%t"