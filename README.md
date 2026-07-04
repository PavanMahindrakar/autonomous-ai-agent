# Autonomous AI Agent

An autonomous AI agent built with **FastAPI** and **OpenAI** that understands natural language requests, generates its own execution plan, executes tasks sequentially, and produces a professional Microsoft Word (`.docx`) document.

This project was developed as part of a **Python AI Engineer – Autonomous Agents Build Challenge** and demonstrates autonomous planning, reasoning, task orchestration, REST API development, and document generation.

---

# Features

* Autonomous task planning from natural language requests
* Multi-step execution pipeline
* Sequential task orchestration
* Professional Microsoft Word document generation
* REST API using FastAPI
* Structured request and response models
* Modular architecture
* Logging and exception handling
* Request validation
* Execution metadata
* Clean separation of concerns

---

# Architecture

```
                User Request
                      │
                      ▼
              FastAPI POST /agent
                      │
                      ▼
                  Planner Agent
          (Generates Execution Plan)
                      │
                      ▼
             Structured Task List
                      │
                      ▼
                Executor Agent
      (Executes Tasks Sequentially)
                      │
                      ▼
             Execution Results
                      │
                      ▼
            Document Generation Tool
                      │
                      ▼
             Microsoft Word (.docx)
                      │
                      ▼
                 API Response
```

---

# Technology Stack

* Python 3.10+
* FastAPI
* OpenAI API
* Pydantic
* python-docx
* Uvicorn

---

# Project Structure

```
autonomous-agent/

│
├── app.py
├── requirements.txt
├── .env
│
├── api/
│   └── routes.py
│
├── agent/
│   ├── planner.py
│   └── executor.py
│
├── services/
│   └── openai_service.py
│
├── prompts/
│   ├── planner_prompt.py
│   └── executor_prompt.py
│
├── tools/
│   ├── document_tool.py
│   └── file_utils.py
│
├── models/
│   ├── request_models.py
│   └── response_models.py
│
├── utils/
│   ├── config.py
│   └── logger.py
│
└── generated_docs/
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
cd autonomous-agent
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

```
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4.1-mini
```

---

# Running the Application

Start the FastAPI server

```bash
uvicorn app:app --reload
```

Server

```
http://127.0.0.1:8000
```

---

# API Endpoint

## POST /agent

### Request

```json
{
  "request": "Create a project proposal for an AI-powered Hospital Management System."
}
```

### Response

```json
{
  "status": "success",
  "message": "Execution completed successfully.",
  "plan": {},
  "execution_results": [],
  "document_path": "generated_docs/document.docx",
  "metadata": {
    "total_tasks": 8,
    "completed_tasks": 8,
    "failed_tasks": 0,
    "execution_time_seconds": 36.5
  }
}
```

---

# Example Requests

## Standard Business Request

```
Create a project proposal for an AI-powered Hospital Management System.
```

## Complex Request

```
Create a technical design document for an AI-powered Inventory Management System. The client has not specified the database, cloud provider, deployment strategy, user roles, security requirements, timeline, or budget. Make reasonable assumptions where necessary and produce a professional document.
```

---

# Autonomous Agent Workflow

### Step 1 — Planning

The Planner analyzes the user's request and generates a structured execution plan.

Example tasks:

* Analyze request
* Generate assumptions
* Executive Summary
* Project Overview
* System Architecture
* Timeline
* Budget
* Conclusion

---

### Step 2 — Execution

Each task is executed sequentially.

The executor:

* Uses outputs from previous tasks as context.
* Generates professional document-ready content.
* Makes reasonable assumptions when information is missing.

---

### Step 3 — Document Generation

The generated content is converted into a formatted Microsoft Word document using `python-docx`.

---

# Engineering Improvement

## Multi-step Planning

This project implements **Multi-step Planning** as the primary engineering improvement.

Instead of generating an entire document in a single LLM prompt, the system first creates a structured execution plan, then executes each task independently.

### Why?

* Improves reasoning for complex requests
* Handles ambiguous requirements through assumption generation
* Produces more structured documents
* Separates planning from execution
* Makes the workflow easier to debug and extend

---

# Logging & Error Handling

The application includes:

* Structured logging
* Request validation
* Exception handling
* Execution timing
* Per-task execution status

---

# Future Improvements

Potential enhancements include:

* Conversation memory
* Retrieval-Augmented Generation (RAG)
* Tool calling
* Retry and fallback logic
* Reflection / self-review agent
* Streaming responses
* Multi-agent workflows
* Database persistence
* Authentication and authorization

---

# License

This project was developed for educational and technical assessment purposes.
