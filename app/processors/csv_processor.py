import pandas as pd
from fastapi import UploadFile

async def process_csv(file: UploadFile):
    df = pd.read_csv(file.file)

    # Simple preprocessing
    df.fillna("", inplace=True)

    text = "\n".join(df.astype(str).apply(" ".join, axis=1))
    chunks = [text[i:i+500] for i in range(0, len(text), 500)]

    return chunks
