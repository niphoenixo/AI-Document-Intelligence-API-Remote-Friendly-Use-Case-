from fastapi import FastAPI
from app.api.v1.document_routes import router as document_router
from app.api.v1.query_routes import router as query_router

app = FastAPI(
    title="AI Document Intelligence API",
    version="1.0.0"
)

app.include_router(document_router, prefix="/api/v1/documents", tags=["Documents"])
app.include_router(query_router, prefix="/api/v1/query", tags=["Query"])
