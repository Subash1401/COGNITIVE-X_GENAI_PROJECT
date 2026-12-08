
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
import uuid
import shutil

from backend.schemas import ChatRequest, ChatResponse
from rag.ingestion import extract_file
from rag.chunking import chunk_text
from rag.embeddings import embed_texts
from rag.vector_store import add_chunks, collection, delete_file
from rag.pipeline import retrieve
from core.llm import answer_question
from agent.agent import run_agent
from memory.conversation import get_history, add_message


app = FastAPI(title="COGNITIVE-X", version="1.0")

UPLOAD_DIR = Path("data")
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/")
def root():
    return {
        "status": "COGNITIVE-X is running",
        "documents": collection.count()
    }


@app.get("/health")
def health():
    return {
        "ok": True,
        "documents": collection.count()
    }


@app.post("/upload")
async def upload(file: UploadFile = File(...)):

    filename = file.filename or ""
    extension = Path(filename).suffix.lower()

    if extension not in [".pdf", ".docx", ".txt"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT supported"
        )

    stored_name = uuid.uuid4().hex + "_" + Path(filename).name
    file_path = UPLOAD_DIR / stored_name

    with file_path.open("wb") as f:
        shutil.copyfileobj(file.file, f)

    try:
        pages = extract_file(file_path)
        records = []

        for page, text in pages:
            chunks = chunk_text(text)

            for index, chunk in enumerate(chunks):
                record = {
                    "id": f"{stored_name}_{page}_{index}",
                    "text": chunk,
                    "metadata": {
                        "filename": filename,
                        "stored_name": stored_name,
                        "page": page,
                        "chunk": index
                    }
                }

                records.append(record)

        if records:
            texts = [item["text"] for item in records]
            embeddings = embed_texts(texts)

            for item, embedding in zip(records, embeddings):
                item["embedding"] = embedding

            add_chunks(records)

        return {
            "filename": filename,
            "pages": len(pages),
            "chunks": len(records),
            "message": "Processed and indexed"
        }

    except Exception as e:
        file_path.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/documents")
def documents():

    if collection.count() == 0:
        return []

    data = collection.get(include=["metadatas"])
    metadata = data["metadatas"]

    filenames = set()

    for item in metadata:
        name = item.get("filename")

        if name:
            filenames.add(name)

    return [
        {"filename": name}
        for name in sorted(filenames)
    ]


@app.delete("/documents/{filename}")
def remove_document(filename: str):

    delete_file(filename)

    return {
        "deleted": filename
    }


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):

    history = req.history or get_history(req.session_id)

    context = ""
    sources = []
    query_type = "GENERAL"

    if req.use_documents and collection.count() > 0:

        result = retrieve(req.message)

        context = result["context"]
        sources = result["sources"]
        query_type = result["query_type"]

    if req.message.lower().startswith("calculate:"):
        answer = run_agent(req.message, context)
    else:
        answer = answer_question(
            req.message,
            history,
            context
        )

    add_message(req.session_id, "user", req.message)
    add_message(req.session_id, "assistant", answer)

    return ChatResponse(
        answer=answer,
        sources=sources,
        query_type=query_type
    )
