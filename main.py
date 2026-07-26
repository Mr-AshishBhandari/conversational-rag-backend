from fastapi import FastAPI, UploadFile
from pypdf import PdfReader
from io import BytesIO
from contextlib import asynccontextmanager
import uvicorn

from services.chunking import Chunker
from services.embeddingandvectorstore import PineconeDocumentStore
from database.redis import redis, add_message, get_history

from prompt import chat_prompt
from config import get_agent


@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis.ping()
    print("Redis Connected")
    yield
    await redis.close()


app = FastAPI(lifespan=lifespan)

vector_store = PineconeDocumentStore()
chunker = Chunker()
agent = get_agent()


@app.get("/health")
def healthcheck():
    return {"response": "Server running successfully..."}


@app.post("/ingest_docs")
async def ingest_document(file: UploadFile):

    if not file.filename[-3:] in ["txt", "pdf"]:
        return {"response": "Not supported file type"}

    # read text from file
    contents = await file.read()
    if file.filename[-3:] == "pdf":
        pdf = PdfReader(BytesIO(contents))
        text_contents = ""
        for page in pdf.pages:
            text_contents += page.extract_text() or ""
    else:
        text_contents = contents.decode("utf-8")

    # chunking text and return documents
    documents = chunker.chunk(text=text_contents)

    # embeddings and vector_store
    for i, document in enumerate(documents):
        vector_store.store_document(document_id=f"{file.filenames}", document=document)

    # save metadata in postgresql

    return {
        "filename": file.filename,
        "chunks_created": len(documents),
        "message": "Document successfully embedded and stored",
    }


@app.post("/chat")
async def chat(message: str):

    session_id = "123" # to be generated automatically

    await add_message(session_id=session_id, role="user", content=message)

    chat_history = await get_history(session_id=session_id)

    formated_chat_history = "\n".join([f"{msg['role']}: {msg['content']}" for msg in chat_history])

    #semantic search
    context = vector_store.search_context(message)

    prompt = chat_prompt(chat_history=formated_chat_history,context=context)

    response = agent.invoke(prompt).content

    await add_message(session_id=session_id, role="assistant", content=response)

    return {"response": response}

if __name__=='__main__':
    uvicorn.run(app=app,host='127.0.0.1',port=5000)