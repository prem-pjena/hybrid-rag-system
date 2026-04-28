# 🚀 GenAI Backend System

A production-minded GenAI backend built with FastAPI and local LLM integration. This project focuses on backend architecture, model routing, observability, and scalable AI system design — not just calling an LLM.

---

## 🧠 Overview

This system is being developed as a real-world AI backend project with a strong focus on engineering fundamentals and production thinking.

Instead of building a simple chatbot, the goal is to build a structured backend that can:

- Receive and validate user requests
- Route queries intelligently
- Use LLMs efficiently
- Track latency and token usage
- Scale into RAG / multi-model systems later

Core engineering principles followed:

- Separation of concerns  
- Modular architecture  
- Cost-aware system design  
- Observability first  
- Scalability mindset

---

## 🏗️ Current Architecture

    Client
      ↓
    FastAPI App
      ↓
    /chat Endpoint
      ↓
    Request Validation
      ↓
    LLMService
      ├── build_prompt()
      ├── call_llm()
      └── generate_reply()
      ↓
    Ollama Local Model
      ↓
    Structured JSON Response

---

## 📁 Current Project Structure

    project1/
    ├── router/
    │   ├── classifier.py
    │   ├── model_router.py
    │   └── chat_router.py
    ├── service/
    │   └── llm_service.py
    ├── core/
    │   └── config.py
    ├── main.py
    ├── requirements.txt
    ├── .env
    └── README.md

---

## ✅ Features Implemented

### Backend Engineering

- FastAPI server  
- Structured route handling  
- Layered architecture  
- Environment config management

### AI System Design

- Prompt-based LLM backend  
- Query complexity classifier  
- Model routing logic  
- Local LLM integration via Ollama

### Observability

- Response latency tracking  
- Input/output token tracking  
- Structured JSON responses

---

## 🔌 API Usage

### POST `/chat`

### Request

    {
      "message": "Explain Python loops"
    }

### Response

    {
      "success": true,
      "data": {
        "result": "...",
        "metrics": {
          "latency_ms": 820,
          "input_tokens": 18,
          "output_tokens": 64,
          "total_tokens": 82
        }
      }
    }

---

## ⚙️ Run Locally

### 1. Create Virtual Environment

    python3 -m venv venv
    source venv/bin/activate

### 2. Install Dependencies

    pip install -r requirements.txt

### 3. Run Ollama

    ollama serve

### 4. Start API Server

    uvicorn main:app --reload

---

## 🧱 Tech Stack

- Python  
- FastAPI  
- Pydantic  
- Ollama  
- python-dotenv  
- Uvicorn  
- Git

---

## 🚧 Future Roadmap

### Reliability

- Retry logic  
- Timeout handling  
- Fallback models  
- Error logging

### Performance

- Redis caching  
- Async endpoints  
- Streaming responses

### RAG System

- Embeddings  
- FAISS / Vector DB  
- Retrieval pipelines

### Production Scale

- Authentication  
- Monitoring dashboards  
- Docker deployment  
- CI/CD

---

## 💰 Engineering Principles Used

- Build maintainable systems  
- Measure systems early  
- Route compute intelligently  
- Keep components loosely coupled  
- Avoid overengineering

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

- Multi-model routing  
- RAG pipelines  
- Cost optimization  
- Low latency responses  
- Reliable AI APIs  
- Interview-ready architecture