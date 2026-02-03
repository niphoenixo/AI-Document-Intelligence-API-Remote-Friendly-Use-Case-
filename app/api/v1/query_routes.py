from fastapi import APIRouter
from app.schemas.query_schema import QueryRequest
from app.services.llm_service import answer_question

router = APIRouter()

@router.post("/")
async def query_document(payload: QueryRequest):
    response = await answer_question(payload.question)
    return {"answer": response}
