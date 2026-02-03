from langchain.llms.openai import OpenAI

llm = OpenAI()

async def answer_question(question: str):
    return llm(question)
