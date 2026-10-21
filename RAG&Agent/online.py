import streamlit as st
import uuid
from agent import agent_chain
from memory import wrap_with_memory

st.set_page_config(page_title="智能问答", layout="wide")
st.title("智能助手（带记忆+RAG）")

# 初始化session_id
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# 初始化消息历史显示
if "messages" not in st.session_state:
    st.session_state.messages = []

# 显示历史消息
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 用户输入
if prompt := st.chat_input("请输入您的问题"):
    # 添加用户消息到界面
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 调用Agent
    with st.chat_message("assistant"):
        with st.spinner("思考中..."):
            # 使用带记忆的包装器
            chain_with_memory = wrap_with_memory(agent_chain, st.session_state.session_id)
            # 调用链
            response = chain_with_memory.invoke(
                {"question": prompt},
                config={"configurable": {"session_id": st.session_state.session_id}}
            )
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})