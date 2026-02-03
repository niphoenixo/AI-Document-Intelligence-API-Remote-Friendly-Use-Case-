import pdfplumber
from fastapi import UploadFile

async def process_pdf(file: UploadFile):
    text = ""

    with pdfplumber.open(file.file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    chunks = [text[i:i+500] for i in range(0, len(text), 500)]
    return chunks
