import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from app.core.config import settings

class IndexingAgent:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(api_key=settings.OPENAI_API_KEY)
        self.vector_store_path = os.path.join(settings.VECTOR_STORE_DIR, "faiss_index")

    def index_document(self, text: str, source: str):
        # 1. Chunking
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100
        )
        texts = text_splitter.split_text(text)
        metadatas = [{"source": source} for _ in texts]

        # 2. Vector Store creation/update
        if os.path.exists(self.vector_store_path):
            # Load existing
            vector_store = FAISS.load_local(
                self.vector_store_path, 
                self.embeddings,
                allow_dangerous_deserialization=True
            )
            vector_store.add_texts(texts, metadatas=metadatas)
        else:
            # Create new
            vector_store = FAISS.from_texts(texts, self.embeddings, metadatas=metadatas)

        # 3. Save to disk
        vector_store.save_local(self.vector_store_path)
        return len(texts)