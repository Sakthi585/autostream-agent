import json
from langchain.schema import Document
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

def setup_rag():
    with open("data/knowledge_base.json") as f:
        kb = json.load(f)

    documents = []
    for section, content in kb.items():
        documents.append(
            Document(page_content=f"{section.upper()} DETAILS: {content}")
        )

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(documents, embeddings)
    return vectorstore.as_retriever()
