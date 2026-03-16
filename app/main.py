from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

import os

from app.db import save_chat

app = FastAPI()

vector_db = None


# serve frontend
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.on_event("startup")
def load_documents():

    global vector_db

    docs_path = "docs"
    documents = []

    if not os.path.exists(docs_path):
        print("Docs folder not found")
        return

    for file in os.listdir(docs_path):

        if file.endswith(".pdf"):

            file_path = os.path.join(docs_path, file)

            loader = PyPDFLoader(file_path)

            documents.extend(loader.load())

    if len(documents) == 0:
        print("No documents loaded")
        return

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_db = FAISS.from_documents(documents, embeddings)

    print("Vector database created")


@app.get("/ask")
def ask(question: str):

    global vector_db

    if vector_db is None:
        return {"error": "Vector DB not ready"}

    results = vector_db.similarity_search(question, k=2)

    answer = ""

    for doc in results:
        answer += doc.page_content + "\n"

    save_chat(question, answer)

    return {
        "question": question,
        "answer": answer
    }