import os
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from app.core.config import settings

class QAAgent:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(api_key=settings.OPENAI_API_KEY)
        self.llm = ChatOpenAI(model="gpt-4o-mini", api_key=settings.OPENAI_API_KEY)
        self.vector_store_path = os.path.join(settings.VECTOR_STORE_DIR, "faiss_index")

    def answer_question(self, query: str):
        if not os.path.exists(self.vector_store_path):
            return {"answer": "No documents have been indexed yet.", "sources": []}

        # 1. Load Vector Store
        vector_store = FAISS.load_local(
            self.vector_store_path, 
            self.embeddings,
            allow_dangerous_deserialization=True
        )
        
        # 2. Create Retriever
        retriever = vector_store.as_retriever(search_kwargs={"k": 3})

        # 3. Define Prompt Template
        template = """Answer the question based only on the following context:
        {context}

        Question: {question}
        """
        prompt = ChatPromptTemplate.from_template(template)

        # 4. Construct the LCEL Chain
        # This replaces RetrievalQA and doesn't require 'langchain.chains'
        chain = (
            {"context": retriever, "question": RunnablePassthrough()}
            | prompt
            | self.llm
            | StrOutputParser()
        )

        # 5. Execute
        try:
            # We get the answer from the chain
            answer = chain.invoke(query)
            
            # We retrieve sources manually for metadata (since LCEL returns string by default)
            source_docs = retriever.invoke(query)
            sources = [doc.metadata.get("source", "Unknown") for doc in source_docs]
            
            return {
                "answer": answer,
                "sources": list(set(sources))
            }
        except Exception as e:
            return {"answer": f"Error processing query: {str(e)}", "sources": []}