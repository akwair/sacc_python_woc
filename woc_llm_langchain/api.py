import os
import sys
import requests
from urllib.parse import quote
import subprocess
from github import Github
from dataclasses import dataclass
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub

# 配置 GitHub Models 的接入点
os.environ["OPENAI_API_KEY"] = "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"

# 初始化模型
# 可用模型列表：https://github.com/marketplace/models
llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0.7,
    max_tokens=1000,
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    base_url=("https://models.inference.ai.azure.com"),
)

# 调用
@tool
def get_weather_for_location(city: str) -> str:
    """获取指定城市的天气。"""
    try:
        encode_city = quote(city)
        response = requests.get(f"https://wttr.in/{city}?format=3",timeout=30)
        if response.status_code == 200:
            return response.text
        else:
            return f"无法获取{city}的天气信息。"
    except Exception as e:
        return f"获取天气信息时发生错误: {e}"

@dataclass
class Context:
    """自定义运行时上下文模式。"""
    user_id: str

@tool
def get_user_location(user_id: str) -> str:
    """根据用户 ID 获取用户位置。"""
    location = "Nanjing" if user_id == "1" else "SF"
    return f"Location for user {user_id} is {location}"

@tool
def open_file_in_editor(file_path: str) -> str:
    """在本地编辑器中打开指定文件。"""
    try:
        if sys.platform == "win32":
            os.startfile(file_path)
        elif sys.platform == "darwin":
            subprocess.run(["open", file_path])
        else:
            subprocess.run(["xdg-open", file_path])
    except Exception as e:
        return f"Error opening file: {e}"
    return f"Opened file: {file_path}"

tools = [get_weather_for_location, get_user_location, open_file_in_editor]

prompt = hub.pull("hwchase17/react")

agent = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,                 
    handle_parsing_errors=True,   
)
# 测试调用
if __name__ == "__main__":
    response = agent_executor.invoke({"input":"What is the weather in Nanjing? And where is user 1 located? Finally, open the file 'test.txt' in my editor."})
    print(response)