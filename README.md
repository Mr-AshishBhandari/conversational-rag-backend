# Conversational RAG Backend API

A FastAPI-based backend system implementing **Document Ingestion** and **Conversational Retrieval-Augmented Generation (RAG)** capabilities.

This project provides REST APIs for uploading documents, extracting and processing text, generating embeddings, storing vectors, and interacting with an AI assistant through a custom RAG pipeline.

The system also includes an **LLM-powered interview booking workflow** that collects candidate information and stores booking details.

---

# 🚀 Features

## 📄 Document Ingestion API

The Document Ingestion API handles the complete document processing workflow.

### Features

- Upload `.pdf` and `.txt` documents
- Extract text from uploaded files
- Apply selectable chunking strategies
- Generate embeddings using Sentence Transformer models
- Store embeddings in Pinecone vector database
- Store document metadata in PostgreSQL database

### Document Processing Pipeline

```
Document Upload
        |
        v
Text Extraction
        |
        v
Chunking Strategy Selection
        |
        v
Text Chunk Generation
        |
        v
Embedding Generation
        |
        v
Store Vectors in Pinecone
        |
        v
Store Metadata in PostgreSQL
```

---

# 💬 Conversational RAG API

A custom Retrieval-Augmented Generation pipeline implemented without using `RetrievalQAChain`.

## Features

- Custom RAG pipeline implementation
- Semantic document retrieval
- Context-aware AI responses
- Multi-turn conversation handling
- Redis-based chat memory
- LLM-powered question answering
- Retrieval of relevant document context
- Interview booking using LLM extraction

---

# 📅 Interview Booking Workflow

The AI assistant can collect interview scheduling information from users.

### Captured Information

- Candidate Name
- Email Address
- Interview Date
- Interview Time

Example:

```json
{
    "name": "John Doe",
    "email": "john@example.com",
    "date": "2026-08-01",
    "time": "10:00 AM"
}
```

The extracted booking information is stored in PostgreSQL.

---

# 🛠️ Tech Stack

## Backend

- FastAPI
- Python

## LLM

- Groq API
- LangChain Groq

Model:

```
llama-3.3-70b-versatile
```

## Embedding Model

```
sentence-transformers/all-MiniLM-L6-v2
```

## Vector Database

- Pinecone

## Database

- PostgreSQL

## Memory Store

- Redis

## AI Architecture

- Retrieval-Augmented Generation (RAG)
- Custom Retrieval Pipeline
- Semantic Search

---


# 🔌 API Endpoints

## Document Ingestion API

### Upload Document

```
POST /ingest
```

### Workflow

1. Upload PDF/TXT file
2. Extract text
3. Apply chunking strategy
4. Generate embeddings
5. Store vectors in Pinecone


---

## Conversational RAG API

### Chat Endpoint

```
POST /chat
```

### Workflow

1. Receive user query
2. Retrieve relevant document chunks
3. Load conversation history from Redis
4. Generate context-aware prompt
5. Send prompt to LLM
6. Return final response

---

# 🧠 RAG Pipeline

```
User Query
      |
      v
Query Embedding Generation
      |
      v
Vector Similarity Search
      |
      v
Retrieve Relevant Chunks
      |
      v
Build Context Prompt
      |
      v
Groq LLM Processing
      |
      v
Generate Final Response
```

---

# ✨ Key Highlights

- ✅ FastAPI REST API backend
- ✅ PDF and TXT document ingestion
- ✅ Multiple chunking strategies
- ✅ Sentence Transformer embeddings
- ✅ Pinecone vector database integration
- ✅ PostgreSQL metadata storage
- ✅ Redis conversation memory
- ✅ Multi-turn chatbot support
- ✅ Custom RAG implementation
- ✅ No RetrievalQAChain usage
- ✅ Groq LLM integration
- ✅ Automated interview scheduling workflow

---

# 📌 Future Improvements

- Add authentication and authorization
- Add Docker deployment
- Add async background processing
- Add streaming LLM responses
- Add RAG evaluation metrics
- Add support for additional vector databases

---
