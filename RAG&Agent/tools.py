import os
import requests
from pydantic import BaseModel, Field
from langchain_core.tools import tool

# ---------- 天气工具 ----------
class WeatherInput(BaseModel):
    location: str = Field(description="城市名称，例如：北京")

@tool("get_weather", args_schema=WeatherInput, return_direct=False)
def get_weather(location: str) -> str:
    """根据城市名称获取实时天气（调用 wttr.in）"""
    try:
        url = f"https://wttr.in/{location}?format=%C+%t&lang=zh"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return f"{location}的天气：{response.text.strip()}"
        else:
            return f"无法获取{location}的天气信息"
    except Exception as e:
        return f"天气查询失败：{str(e)}"

# ---------- 打开文件工具 ----------
class OpenFileInput(BaseModel):
    file_path: str = Field(description="要打开的文件的完整路径")

@tool("open_file", args_schema=OpenFileInput, return_direct=False)
def open_file(file_path: str) -> str:
    """在Windows系统中打开指定文件（使用默认程序）"""
    if not os.path.exists(file_path):
        return f"文件不存在：{file_path}"
    try:
        os.startfile(file_path)
        return f"已尝试打开文件：{file_path}"
    except Exception as e:
        return f"打开文件失败：{str(e)}"

# ---------- RAG检索工具 ----------
class RetrieveInput(BaseModel):
    query: str = Field(description="用户问题或检索关键词")

@tool("retrieve_documents", args_schema=RetrieveInput, return_direct=False)
def retrieve_documents(query: str) -> str:
    """从知识库中检索与问题相关的文档片段"""
    # 注意：retriever模块将在外部初始化，这里使用全局单例
    # 为了避免循环导入，采用延迟导入
    global _retriever
    if _retriever is None:
        from .retriever import get_retriever
        _retriever = get_retriever()
    docs = _retriever.get_relevant_documents(query)
    if not docs:
        return "没有找到相关文档。"
    # 拼接文档内容
    context = "\n\n".join([doc.page_content for doc in docs])
    return f"找到以下相关信息：\n{context}"

# 全局变量持有retriever实例，避免重复加载
_retriever = None

# 收集所有工具
tools = [get_weather, open_file, retrieve_documents]