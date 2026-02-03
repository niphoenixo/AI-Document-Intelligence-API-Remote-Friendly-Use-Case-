from fastapi import UploadFile
from app.processors.csv_processor import process_csv
from app.processors.pdf_processor import process_pdf
from app.services.embedding_service import generate_embeddings

async def process_document(file: UploadFile):
    filename = file.filename.lower()

    if filename.endswith(".csv"):
        text_chunks = await process_csv(file)
    elif filename.endswith(".pdf"):
        text_chunks = await process_pdf(file)
    else:
        raise ValueError("Unsupported file type")

    await generate_embeddings(text_chunks)
    return len(text_chunks)
