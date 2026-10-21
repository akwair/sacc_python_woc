from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

system_template = """你是一个智能助手，可以调用工具来帮助用户。
你有以下工具可用：
- get_weather(location): 查询某个城市的实时天气。
- open_file(file_path): 在Windows系统中打开指定文件。
- retrieve_documents(query): 从知识库中检索与问题相关的文档信息。

请根据用户问题，自主决定是否需要调用工具。如果需要，请按以下格式输出：
工具调用时，使用JSON格式指定工具名称和参数，例如：{{"tool": "get_weather", "args": {{"location": "北京"}}}}
一次只能调用一个工具，等待工具返回结果后继续回答。
如果你认为不需要调用工具，直接回答用户问题。

对话历史：
{chat_history}

用户问题：{question}
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_template),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
])