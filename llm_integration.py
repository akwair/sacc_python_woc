import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

class LLMIntegration:
    """
    DeepSeek LLM 集成类，提供聊天功能和简单的对话记忆管理
    
    功能：
    - 初始化 DeepSeek 聊天模型
    - 维护对话历史（消息列表）
    - 提供聊天接口
    - 支持清空记忆
    """
    def __init__(self):
        api_key = os.getenv("DEEPSEEK_API_KEY")
        if not api_key:
            raise ValueError("DEEPSEEK_API_KEY not found in environment variables")
        
        self.llm = ChatOpenAI(
            model="deepseek-chat",
            temperature=0.7,
            api_key=api_key,
            base_url="https://api.deepseek.com"
        )
        
        self.messages = []
    
    def chat(self, user_input):
        """
        发送用户输入到 DeepSeek 模型并获取响应
        """
        try:
            self.messages.append(HumanMessage(content=user_input))
            response = self.llm.invoke(self.messages)            
            response_content = response.content            
            self.messages.append(AIMessage(content=response_content))
            
            return response_content
        except Exception as e:
            return f"Error during LLM chat: {str(e)}"
    
    def clear_memory(self):
        """
        清空对话记忆（消息列表）
        """
        self.messages.clear()
    
    def get_memory_length(self):
        """
        获取当前对话记忆中的消息数量
        
        Returns:
            int: 消息数量
        """
        return len(self.messages)