# 🚀 GenAI Backend System

A production-minded GenAI backend built with FastAPI and local LLM integration. This project focuses on backend architecture, model routing, semantic processing, observability, and scalable AI system design — not just calling an LLM.

---

## 🧠 Overview

This system is being developed as a real-world AI backend project with a strong focus on engineering fundamentals and production thinking.

Instead of building a simple chatbot, the goal is to build a structured backend that can:

* Receive and validate user requests
* Route queries intelligently
* Use LLMs efficiently
* Convert text into semantic embeddings
* Compute similarity between queries
* Track latency and token usage
* Scale into RAG / multi-model systems later

Core engineering principles followed:

* Separation of concerns
* Modular architecture
* Cost-aware system design
* Observability first
* Scalability mindset

---

## 🏗️ Current Architecture

```
Client
  ↓
FastAPI App
  ↓
/chat Endpoint
  ↓
Request Validation
  ↓
Model Router
  ↓
LLMService
  ├── build_prompt()
  ├── call_llm()
  └── generate_reply()
  ↓
EmbeddingService (semantic layer)
  ├── generate_embedding()
  ├── generate_embeddings()
  └── cosine_similarity()
  ↓
Ollama Local Models
  ↓
Structured JSON Response
```

---

## 📁 Current Project Structure

```
project1/
├── core/
│   └── config.py
├── router/
│   └── chat_router.py
├── service/
│   ├── llm_service.py
│   ├── embedding_service.py
│   ├── classifier_service.py
│   └── model_router_service.py
├── main.py
├── requirements.txt
├── .env
└── README.md
```

---

## ✅ Features Implemented

### Backend Engineering

* FastAPI server
* Structured route handling
* Clean service-based architecture
* Environment config management

### AI System Design

* Prompt-based LLM backend
* Query complexity classification
* Model routing logic (SLM vs LLM)
* Local LLM integration via Ollama

### Semantic Layer (NEW)

* Embedding generation (text → vector)
* Batch embedding processing
* Cosine similarity computation
* Foundation for retrieval & RAG

### Observability

* Response latency tracking
* Input/output token tracking
* Structured JSON responses

---

## 🔌 API Usage

### POST `/chat`

### Request

```
{
  "message": "Explain Python loops"
}
```

### Response

```
{
  "success": true,
  "data": {
    "result": "...",
    "metrics": {
      "latency_ms": 820,
      "input_tokens": 18,
      "output_tokens": 64,
      "total_tokens": 82,
      "model_used": "llama3.2:latest"
    }
  }
}
```

---

## ⚙️ Run Locally

### 1. Create Virtual Environment

```
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run Ollama

```
ollama serve
```

### 4. Pull Required Models

```
ollama pull llama3.2
ollama pull qwen3.5:4b
ollama pull nomic-embed-text
```

### 5. Start API Server

```
uvicorn main:app --reload
```

---

## 🧱 Tech Stack

* Python
* FastAPI
* Pydantic
* Ollama
* python-dotenv
* Uvicorn
* Git

---

## 🚧 Future Roadmap

### Reliability

* Retry logic
* Timeout handling
* Fallback models
* Error logging

### Performance

* Redis caching
* Async endpoints
* Streaming responses

### RAG System

* Vector search (FAISS / Vector DB)
* Retrieval pipelines
* Context-aware responses

### Production Scale

* Authentication
* Monitoring dashboards
* Docker deployment
* CI/CD

---

## 💰 Engineering Principles Used

* Build maintainable systems
* Measure systems early
* Route compute intelligently
* Keep components loosely coupled
* Avoid overengineering

---

## 📌 Status

🚧 Active Development
📈 Built with production mindset

---

## 👨‍💻 Author

Prem Prakash Jena

GitHub: https://github.com/prempjena

---

## 🎯 Final Goal

Build a production-grade GenAI backend capable of:

* Multi-model routing
* Semantic understanding via embeddings
* RAG pipelines
* Cost optimization
* Low latency responses
* Reliable AI APIs
* Interview-ready architecture
