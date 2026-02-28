import hashlib
import os
from pathlib import Path
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader, PyPDFLoader

def calculate_md5(file_path: str) -> str:
    """计算文件的MD5值"""
    hash_md5 = hashlib.md5()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()

def load_documents(file_paths: List[str]) -> List:
    """加载多个文件（支持txt/pdf），返回Document列表"""
    docs = []
    for path in file_paths:
        ext = Path(path).suffix.lower()
        if ext == ".txt":
            loader = TextLoader(path, encoding="utf-8")
        elif ext == ".pdf":
            loader = PyPDFLoader(path)
        else:
            continue  # 忽略不支持的类型
        docs.extend(loader.load())
    return docs

def split_documents(documents, chunk_size=500, chunk_overlap=50):
    """将文档切分为块"""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
    )
    return text_splitter.split_documents(documents)