from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from typing import Dict

# 存储会话历史的内存字典
session_histories: Dict[str, BaseChatMessageHistory] = {}

def get_session_history(session_id: str) -> BaseChatMessageHistory:
    """根据session_id获取或创建历史记录"""
    if session_id not in session_histories:
        session_histories[session_id] = BaseChatMessageHistory()
    return session_histories[session_id]

def wrap_with_memory(runnable, session_id: str):
    """使用RunnableWithMessageHistory包装可运行对象"""
    return RunnableWithMessageHistory(
        runnable,
        get_session_history,
        input_messages_key="question",      # 输入中的用户问题键名
        history_messages_key="chat_history" # 历史记录键名（用于提示词）
    )