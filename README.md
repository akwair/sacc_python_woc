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

# LangChain 工具集

一个基于 LangChain 的 Python 项目，集成 DeepSeek LLM 模型，提供天气查询和故事生成功能。

## 📋 项目概述

本项目实现了基于 LangChain 框架的智能工具集，主要功能包括：
- **DeepSeek LLM 对话**：集成 DeepSeek-chat 模型，支持多轮对话和上下文记忆
- **实时天气查询**：使用 wttr.in 免费服务查询全球城市天气
- **智能故事创作**：根据用户输入的参数生成故事并自动保存为文件

## 🏗️ 项目结构

```
project/
├── main.py                 # 主程序入口（命令行交互界面）
├── llm_integration.py     # DeepSeek LLM 集成模块
├── models.py              # 数据模型定义
├── tools/
│   ├── weather.py         # 天气查询工具（使用 wttr.in API）
│   └── article.py         # 故事编写工具
├── .env                   # 环境变量配置文件
├── requirements.txt       # Python 依赖包列表
└── README.md             # 项目说明文档（本文件）
```

## ✅ 已完成功能

### 1. **LLM 集成模块** (`llm_integration.py`)
- ✅ 集成 DeepSeek-chat 模型（通过 LangChain 的 `ChatOpenAI`）
- ✅ 从 `.env` 文件读取 `DEEPSEEK_API_KEY` 环境变量
- ✅ 实现上下文记忆功能（使用消息列表维护对话历史）
- ✅ 提供聊天接口、清空记忆、获取记忆长度等方法
- ✅ 完整的错误处理和异常捕获

### 2. **天气查询工具** (`tools/weather.py`)
- ✅ 使用 **wttr.in** 免费天气服务（无需 API 密钥）
- ✅ 支持中英文城市名称查询
- ✅ 返回温度、湿度、天气状况、风速等信息
- ✅ 完善的错误处理：网络超时、连接错误、城市未找到等

### 3. **故事编写工具** (`tools/article.py`)
- ✅ 接收用户输入的故事主题、风格、长度参数
- ✅ 调用 DeepSeek LLM 生成故事内容
- ✅ 自动保存为 TXT 文件（文件名格式：`story_YYYYMMDD_HHMMSS.txt`）
- ✅ 文件包含元数据（主题、风格、长度、生成时间）

### 4. **主程序** (`main.py`)
- ✅ 简洁的命令行交互界面
- ✅ 菜单选项：
  1. **与 LLM 对话** - 支持多轮对话，记忆上下文
  2. **查询天气** - 输入城市名称获取实时天气
  3. **生成故事** - 根据参数创作并保存故事
  4. **清空对话记忆** - 重置 LLM 对话历史
  5. **退出程序**
- ✅ 友好的用户提示和输入验证
- ✅ 友好的错误处理和程序退出

## 🔧 环境配置

### 前置要求
- Python 3.13.9
- DeepSeek API 密钥

### 安装步骤

1. **克隆或下载项目**
   ```bash
   cd d:\coding\code_langchain\project
   ```

2. **安装依赖包**
   ```bash
   pip install -r requirements.txt
   ```

3. **配置环境变量**
   创建或编辑 `.env` 文件，添加您的 DeepSeek API 密钥：
   ```
   DEEPSEEK_API_KEY=sk-your_deepseek_api_key_here
   ```
   **注意**：天气查询使用 wttr.in 服务，无需 API 密钥。

4. **运行程序**
   ```bash
   python main.py
   ```

## ⚠️ 注意事项

1. **API 密钥安全**：请妥善保管 `.env` 文件中的 API 密钥
2. **网络连接**：天气查询和 LLM 对话需要网络连接，尤其是天气查询，需要科学上网
3. **对话限制**：由于 LLM 记忆管理是手动的，每次都会发送全部历史信息，所以比较耗token，对长对话不友好
3. **天气服务**：wttr.in 可能偶尔不可用，如遇网络超时请稍后重试
4. **故事生成时间**：根据故事长度和网络状况，生成时间可能有所不同

## 📝 技术细节

### 依赖包
- `langchain` & `langchain-openai` - LLM 框架集成
- `langchain-deepseek` - DeepSeek 专用适配器
- `python-dotenv` - 环境变量管理
- `requests` - HTTP 请求库

## 🙏 致谢

- [LangChain](https://www.langchain.com/) - LLM 应用开发框架
- [DeepSeek](https://www.deepseek.com/) - 提供免费强大的 AI 模型
- [wttr.in](https://wttr.in/) - 免费的天气查询服务

---