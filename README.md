\# Agentic Text-to-SQL System



This repository contains the implementation for Task 3 (Pipeline) and Task 4 (FastAPI Agent).



\## Setup Instructions



1\. \*\*Install dependencies:\*\*

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```



2\. \*\*Configure Environment Variables:\*\*

&#x20;  Create a `.env` file in the root directory:

&#x20;  ```env

&#x20;  DB\_HOST=localhost

&#x20;  DB\_NAME=classicmodels

&#x20;  DB\_USER=your\_username

&#x20;  DB\_PASS=your\_password

&#x20;  DB\_PORT=5432

&#x20;  GEMINI\_API\_KEY=your\_gemini\_api\_key

&#x20;  ```



\## Running the Tasks



\### Task 3: Pipeline Execution

To execute the pipeline script directly:

```bash

python task3/executor.py

```



\### Task 4: FastAPI Agent API

To start the FastAPI server for the agent:

```bash

uvicorn task4.main:app --reload

```

Once running, you can access the interactive API docs at `http://127.0.0.1:8000/docs`.

