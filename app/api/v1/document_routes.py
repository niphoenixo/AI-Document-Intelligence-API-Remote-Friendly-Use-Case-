from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.document_service import process_document

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        result = await process_document(file)
        return {
            "status": "success",
            "filename": file.filename,
            "chunks": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
