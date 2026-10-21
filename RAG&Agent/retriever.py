import os
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from config import DASHSCOPE_API_KEY, EMBEDDING_MODEL, CHROMA_DB_DIR, COLLECTION_NAME

embeddings = DashScopeEmbeddings(
    model=EMBEDDING_MODEL,
    dashscope_api_key=DASHSCOPE_API_KEY
)

def get_vector_store():
    """获取或创建Chroma向量存储"""
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_DB_DIR
    )

def get_retriever(k=4):
    """获取检索器，返回相似度最高的k个文档"""
    vector_store = get_vector_store()
    return vector_store.as_retriever(search_kwargs={"k": k})

def add_documents_to_db(documents):
    """将文档列表添加到向量数据库"""
    vector_store = get_vector_store()
    vector_store.add_documents(documents)
    vector_store.persist()