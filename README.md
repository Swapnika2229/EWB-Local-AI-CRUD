# EWB Local AI Powered CRUD API

A Student Management CRUD API integrated with a Local AI assistant, developed as part of the EWB EduTech Python with AI Internship.

The project combines FastAPI, SQLite, and Ollama to provide student record management and AI-powered question answering with a stored conversation history.

## Features

- **Student Management:** Create, read, update, and delete student records.
- **REST API:** Built using FastAPI.
- **Database Integration:** SQLite database for persistent storage.
- **Local AI Integration:** Uses Ollama with the `llama3.2` model.
- **AI Question Answering:** Submit questions to the local AI assistant.
- **AI History:** Stores AI interactions for later retrieval.
- **API Documentation:** Interactive Swagger UI.
- **Error Handling:** Handles requests for nonexistent student records.
- **Linux Service Deployment:** Configured using a systemd service in WSL.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| SQLite | Database |
| Ollama | Local AI model runtime |
| Llama 3.2 | AI language model |
| Uvicorn | ASGI server |
| Swagger UI | API testing and documentation |
| WSL | Linux service environment |
| systemd | API service management |

## Project Structure

```text
EWB-Local-AI-CRUD/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── ewb-local-ai-crud.service
├── students.db
│
├── screenshots/
│   ├── swagger-ui.png
│   ├── crud-testing.png
│   ├── ai-response.png
│   ├── ai-response2.png
│   └── systemd-status.png
│
├── venv/
└── venv-linux/
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/EWB-Local-AI-CRUD.git
cd EWB-Local-AI-CRUD
```

Replace `YOUR-GITHUB-USERNAME` with your GitHub username.

### 2. Create a Python Virtual Environment

```powershell
python -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Run the API

```powershell
uvicorn main:app --host 0.0.0.0 --port 8000
```

### 5. Access the API

- API Root: http://localhost:8000/
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

The Local AI functionality requires Ollama and the configured `llama3.2` model to be available.

## API Endpoints

### Student Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API root |
| GET | `/students` | Retrieve all students |
| POST | `/students` | Create a student |
| GET | `/students/{student_id}` | Retrieve a student |
| PUT | `/students/{student_id}` | Update a student |
| DELETE | `/students/{student_id}` | Delete a student |

### AI Assistant

| Method | Endpoint | Description |
|---|---|---|
| POST | `/ai/ask` | Ask a question to the local AI assistant |
| GET | `/ai/history` | Retrieve AI interaction history |

## Testing and Validation

The following API operations were tested successfully through Swagger UI:

- Student creation
- Student retrieval
- Student updates
- Student deletion
- Retrieval of all students
- AI question answering
- AI interaction history retrieval
- Error handling for nonexistent student IDs

### Test Results

| Test | Expected Result | Status |
|---|---|---|
| Create Student | HTTP 201 Created | Passed |
| Read Student | HTTP 200 OK | Passed |
| Update Student | HTTP 200 OK | Passed |
| Retrieve Students | HTTP 200 OK | Passed |
| Delete Student | HTTP 200 OK | Passed |
| AI Question | HTTP 200 OK | Passed |
| AI History | HTTP 200 OK | Passed |
| Get Nonexistent Student | HTTP 404 Not Found | Passed |
| Delete Nonexistent Student | HTTP 404 Not Found | Passed |

## Screenshots

### 1. Swagger UI – API Documentation

![Swagger UI](screenshots/swagger-ui.png.png)

### 2. Student CRUD Operations

![Student CRUD Testing](screenshots/crud-testing.png.png)

### 3. AI Assistant Responses

![AI Assistant Response](screenshots/ai-response.png.png)

![AI Assistant Response 2](screenshots/ai-response2.png.png)

### 4. AI Interaction History

![AI History](screenshots/ai-history.png.png)

![AI History 2](screenshots/ai-history2.png.png)

### 5. Error Handling

![Error Handling](screenshots/error-handling.png.png)

![Error Handling 2](screenshots/error-handling2.png.png)

### 6. systemd Service Status

![systemd Service Status](screenshots/systemd-status.png.png)


## Deployment

The application was configured as a Linux systemd service in WSL.

Service name:

```text
ewb-local-ai-crud.service
```

Useful service management commands:

```bash
sudo systemctl status ewb-local-ai-crud.service
```

```bash
sudo systemctl restart ewb-local-ai-crud.service
```

```bash
sudo journalctl -u ewb-local-ai-crud.service -f
```

## Learning Outcomes

- Developed REST APIs using FastAPI.
- Implemented CRUD operations with SQLite.
- Integrated a local Large Language Model using Ollama.
- Tested APIs using Swagger UI.
- Implemented HTTP error handling.
- Configured and managed a Linux systemd service.
- Practiced API deployment and debugging using WSL.

## Internship

**EWB EduTech – Python with AI Internship**

Batch: 4

Project: Student CRUD & Local AI Powered API

## Author

Swapnika Mohanty

B.Tech – Computer Science and Engineering
