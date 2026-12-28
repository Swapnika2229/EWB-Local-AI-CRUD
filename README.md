# Local AI-Powered CRUD API

A Python backend application built with **FastAPI, SQLite, Ollama, and systemd**. This project provides RESTful CRUD operations for student records and integrates a locally running Llama 3.2 model to answer AI-powered questions. AI questions and responses are stored in the database for later retrieval.

## Features

- **REST API:** Create, read, update, and delete student records.
- **Database Persistence:** Stores student data and AI conversation history using SQLite.
- **Local AI Integration:** Uses Ollama with the Llama 3.2 model without requiring paid AI API keys.
- **AI Question Endpoint:** Accepts questions and returns locally generated answers.
- **AI History:** Stores and retrieves previous questions and answers.
- **Swagger Documentation:** Interactive API documentation through FastAPI.
- **Linux Background Service:** Runs FastAPI using systemd with automatic restart configuration.

## Tech Stack

- Python
- FastAPI
- Pydantic
- SQLite
- Ollama
- Llama 3.2
- Uvicorn
- Linux / WSL Ubuntu
- systemd

## API Endpoints

### Student CRUD

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | Retrieve all students |
| POST | `/students` | Create a student |
| GET | `/students/{student_id}` | Retrieve a student by ID |
| PUT | `/students/{student_id}` | Update a student |
| DELETE | `/students/{student_id}` | Delete a student |

### AI Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/ai/ask` | Ask a question to the local Llama model |
| GET | `/ai/history` | Retrieve saved AI question and answer history |

## Project Screenshots

### Swagger API Documentation
![Swagger UI](screenshots/swagger-ui.png)

### Student CRUD Testing
![CRUD Testing](screenshots/crud-testing.png)

### AI Response
![AI Response](screenshots/ai-response.png)

![AI Response Continued](screenshots/ai-response2.png)

### Systemd Service Status
![systemd Status](screenshots/systemd-status.png)

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/Swapnika2229/EWB-Local-AI-CRUD.git
cd EWB-Local-AI-CRUD
```

### 2. Create a Python virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / WSL Ubuntu:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Install and run Ollama

Download Ollama from:

https://ollama.com/

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Run the model:

```bash
ollama run llama3.2
```

### 5. Configure Ollama connectivity

Ensure that the FastAPI application can reach the Ollama server.

Update the `OLLAMA_URL` setting in `main.py` to the correct Ollama API address for your environment.

The Ollama generation endpoint is:

```text
/api/generate
```

### 6. Run the FastAPI application

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Documentation

Once the application is running, open:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

Use Swagger UI to test all CRUD and AI endpoints interactively.

## Running as a Linux systemd Service

The application can run as a Linux background service.

**Service name:**

```text
ewb-local-ai-crud.service
```

Useful commands:

Start the service:

```bash
sudo systemctl start ewb-local-ai-crud.service
```

Stop the service:

```bash
sudo systemctl stop ewb-local-ai-crud.service
```

Restart the service:

```bash
sudo systemctl restart ewb-local-ai-crud.service
```

Check service status:

```bash
sudo systemctl status ewb-local-ai-crud.service
```

Enable automatic startup:

```bash
sudo systemctl enable ewb-local-ai-crud.service
```

View service logs:

```bash
sudo journalctl -u ewb-local-ai-crud.service -n 30 --no-pager
```

## Learning Outcomes

- Building RESTful APIs with FastAPI
- Implementing database-backed CRUD operations
- Integrating local open-source language models
- Persisting AI question and answer history
- Deploying and managing Linux services using systemd
- Testing APIs through Swagger UI

## Project Purpose

This project was developed as part of the **EWB EduTech Python with AI Internship** to demonstrate backend API development, local AI integration, database persistence, and Linux service deployment.
