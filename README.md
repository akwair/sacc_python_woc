# 2026年Python组寒假大作战题目文档

## 一、FastAPI 实现简单管理系统

### 1. 必做任务
- **任务 1**: 搭建一个基本的 FastAPI 项目，包含以下功能：
  - 创建一个简单的430管理系统，支持增、删、改、查等操作。
  - 具体接口查看接口文档（ https://app.apifox.com/invite/project?token=2_KdCWawSm1FdgAOLL-aH ）。
- **任务 2**: 为用户管理系统添加持久化功能。
  - 使用 SQLite、MySQL 或文本文件存储用户数据。
  - 如果使用数据库，可以选择 sqlite3 或 mysql-connector 进行数据库操作。
  - 确保用户数据在服务重启后不会丢失。

### 2. 选做任务
- **任务 1**: 为430管理系统的所有接口添加详细的输入和输出验证。
  - 使用 Pydantic 模型定义输入数据的格式和约束。
  - 确保接口能够正确处理无效输入并返回适当的错误信息。
- **任务 2**: 实现接口请求频率限制（如限流），防止接口被恶意刷取。

#### 示例：获取用户列表接口
1. 安装 FastAPI 和 Uvicorn：
   ```bash
   pip install fastapi uvicorn
   ```
2. 创建一个名为 `main.py` 的文件，并添加以下代码：
   ```python
   from fastapi import FastAPI

   app = FastAPI()

   users = []

   @app.get("/users")
   async def get_users():
       return users
   ```
3. 运行项目：
   ```bash
   uvicorn main:app --reload
   ```
4. 打开浏览器访问 `http://127.0.0.1:8000/docs`，测试接口。

## 二、LangChain 实现简单 Agent

### 1. 必做任务
- **任务 1**: 集成一个开源的 LLM（网上免费api的很多，任何免费api的就行，没必要去买，但要小心不正规网站，会很不安全可以试试OpenRouter https://openrouter.ai），并通过 LangChain 调用。
- **任务 2**：做一些简单的工具集，比如查询当地实时天气的工具，打开某个文件的函数

### 2. 选做任务
- **任务 1**: 为 Agent 添加上下文记忆功能，使其能够记住用户的上下文对话。
- **任务 2**: 实现一个简单的 RAG（检索增强生成）系统。
  - 使用 LangChain 的检索工具（如 `RetrievalQA`）。
  - 构建一个文档检索器（例如基于 FAISS 或 Chroma 的向量数据库）。
  - 让 Agent 能够从文档中检索相关信息并生成回答。
- **任务 3**：学习一下提示词工程，并好好调试你的prompt,如果你能讲讲你对拷打ai的新的那就太好了

#### 示例：创建一个简单的问答 Agent
这个示例过于简单并且可能行不通，你需要根据你的api网站的文档来具体调用，而工具集可以简单写一些，你也可以有自己的想法来拓展工具集
1. 安装 LangChain 和所需依赖：
   ```bash
   pip install langchain openai
   ```
2. 创建一个名为 `agent.py` 的文件，并添加以下代码：
   ```python
   from langchain.llms import OpenAI
   from langchain.chains import ConversationChain

   llm = OpenAI(temperature=0.7)
   conversation = ConversationChain(llm=llm, verbose=True)

   while True:
       query = input("你: ")
       response = conversation.run(query)
       print(f"Agent: {response}")
   ```
3. 运行代码并与 Agent 进行对话。

# 对新分支的说明 简单的430管理系统
- 支持用户的注册、登录及预约的增删改查
- 使用 SQLite存储用户数据。
- 访问<http://127.0.0.1:8000/docs#>进行互动