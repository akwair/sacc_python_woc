from typing import Dict, Any
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_models import ChatTongyi
from config import DASHSCOPE_API_KEY, LLM_MODEL
from tools import tools
from prompts import prompt

# 初始化模型
model = ChatTongyi(
    model=LLM_MODEL,
    dashscope_api_key=DASHSCOPE_API_KEY,
    temperature=0.7
)

# 将工具绑定到模型（启用工具调用功能）
model_with_tools = model.bind_tools(tools)

def parse_ai_output(ai_message) -> Dict[str, Any]:
    """解析模型输出，判断是否需要调用工具"""
    if ai_message.tool_calls:
        # 有工具调用请求
        tool_call = ai_message.tool_calls[0]  # 简化处理，只取第一个
        return {
            "action": "tool_call",
            "tool_name": tool_call["name"],
            "tool_args": tool_call["args"]
        }
    else:
        # 普通文本回答
        return {
            "action": "final_answer",
            "content": ai_message.content
        }

def execute_tool(tool_name: str, tool_args: Dict) -> str:
    """执行具体工具并返回结果字符串"""
    for tool in tools:
        if tool.name == tool_name:
            # 工具是函数，直接调用
            return tool.func(**tool_args)
    return f"错误：找不到工具 {tool_name}"

def agent_loop(inputs: Dict) -> str:
    """
    核心循环：反复调用模型，执行工具，直到得到最终回答。
    inputs: {"question": str, "chat_history": List[BaseMessage]}
    """
    messages = prompt.format_messages(**inputs)  # 构建消息列表
    max_iterations = 5  # 防止无限循环
    for _ in range(max_iterations):
        # 调用模型
        response = model_with_tools.invoke(messages)
        # 解析输出
        parsed = parse_ai_output(response)
        if parsed["action"] == "final_answer":
            return parsed["content"]
        else:
            # 执行工具
            tool_result = execute_tool(parsed["tool_name"], parsed["tool_args"])
            # 将工具调用和结果加入消息历史
            messages.append(response)  # AI的工具调用请求
            messages.append({
                "role": "tool",
                "tool_call_id": response.tool_calls[0]["id"],
                "content": tool_result
            })
            # 继续循环
    return "已达到最大迭代次数，无法生成最终回答。"

# 构建LCEL链
agent_chain = (
    RunnablePassthrough.assign(  # 确保输入包含chat_history
        chat_history=lambda x: x.get("chat_history", [])
    )
    | RunnableLambda(agent_loop)
    | StrOutputParser()
)