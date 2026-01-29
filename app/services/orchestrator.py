import shutil
import os
from fastapi import UploadFile
from app.agents.ingestion import IngestionAgent
from app.agents.indexing import IndexingAgent
from app.agents.qa import QAAgent
from app.core.config import settings

class Orchestrator:
    def __init__(self):
        self.ingestion = IngestionAgent()
        self.indexing = IndexingAgent()
        self.qa = QAAgent()

    async def handle_upload(self, file: UploadFile):
        # 1. Save File Locally
        file_location = os.path.join(settings.STORAGE_DIR, file.filename)
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # 2. Ingestion Agent (Parsing)
        raw_text = self.ingestion.process_file(file_location, file.content_type)
        
        # 3. Indexing Agent (Embedding)
        chunks_count = self.indexing.index_document(raw_text, source=file.filename)
        
        return {
            "filename": file.filename, 
            "status": "Success", 
            "chunks_processed": chunks_count
        }

    def handle_query(self, question: str):
        # QA Agent
        return self.qa.answer_question(question)