from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.services.orchestrator import Orchestrator

router = APIRouter()
orchestrator = Orchestrator()

@router.post("/upload/")
async def upload_document(file: UploadFile = File(...)):
    try:
        result = await orchestrator.handle_upload(file)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/query/")
async def ask_question(question: str = Form(...)):
    try:
        response = orchestrator.handle_query(question)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))