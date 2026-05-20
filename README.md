# Agentic Text-to-SQL System

This repository contains the implementation for Task 3 (Pipeline) and Task 4 (FastAPI Agent).

## Setup Instructions

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment Variables:**
   Create a `.env` file in the root directory:
   ```env
   DB_HOST=localhost
   DB_NAME=classicmodels
   DB_USER=your_username
   DB_PASS=your_password
   DB_PORT=5432
   GEMINI_API_KEY=your_gemini_api_key
   ```

## Running the Tasks

### Task 3: Pipeline Execution
To execute the pipeline script directly:
```bash
python task3/executor.py
```

### Task 4: FastAPI Agent API
To start the FastAPI server for the agent:
```bash
uvicorn task4.main:app --reload
```

Once running, you can access the interactive API docs at `http://127.0.0.1:8000/docs`.
