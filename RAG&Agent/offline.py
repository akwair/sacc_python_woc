import streamlit as st
import os
from pathlib import Path
from utils import calculate_md5, load_documents, split_documents
from retriever import add_documents_to_db
from config import UPLOAD_DIR

st.set_page_config(page_title="知识库构建", layout="wide")
st.title("离线知识库构建")

# 初始化已上传文件的MD5记录（存储在session_state中）
if "uploaded_md5" not in st.session_state:
    st.session_state.uploaded_md5 = set()

uploaded_files = st.file_uploader(
    "上传文档（支持txt/pdf）",
    type=["txt", "pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    for uploaded_file in uploaded_files:
        # 保存临时文件
        file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        # 计算MD5
        md5 = calculate_md5(file_path)
        
        # 去重检查
        if md5 in st.session_state.uploaded_md5:
            st.warning(f"文件 {uploaded_file.name} 已上传过，跳过处理。")
            os.remove(file_path)  # 删除重复文件
            continue
        
        # 新文件，处理并加入知识库
        st.session_state.uploaded_md5.add(md5)
        with st.spinner(f"正在处理 {uploaded_file.name} ..."):
            docs = load_documents([file_path])
            chunks = split_documents(docs)
            add_documents_to_db(chunks)
            st.success(f"{uploaded_file.name} 处理完成，已加入知识库！")
    
    st.info("所有文件处理完毕。")

# 显示当前已上传文件MD5记录（可选）
if st.session_state.uploaded_md5:
    st.subheader("已处理文件的MD5记录")
    for md5 in st.session_state.uploaded_md5:
        st.code(md5)