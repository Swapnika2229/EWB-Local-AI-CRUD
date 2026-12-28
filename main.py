import json
import sqlite3
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import Optional
from urllib import error, request

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# --- Configuration ---
DB_NAME = "students.db"
OLLAMA_URL = "http://172.26.224.1:11434/api/generate"
DEFAULT_OLLAMA_MODEL = "llama3.2"  # Change to your installed model, e.g. "llama3.2"


# --- Database Helpers ---
def get_db() -> sqlite3.Connection:
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Lets us convert rows directly to dicts
    return conn


def init_db() -> None:
    """Create the students and ai_history tables if they do not exist."""
    conn = get_db()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                grade TEXT NOT NULL,
                email TEXT
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS ai_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                model TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


# --- FastAPI App ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="Student CRUD & Local AI API",
    description="Beginner-friendly FastAPI app with SQLite CRUD and local Ollama integration.",
    lifespan=lifespan,
)


# --- Request Models ---
class StudentInput(BaseModel):
    name: str
    age: int
    grade: str
    email: Optional[str] = None


class AIQuestionInput(BaseModel):
    question: str
    model: str = DEFAULT_OLLAMA_MODEL
    include_students: bool = True


# --- Home Endpoint ---
@app.get("/")
def home():
    return {
        "message": "Welcome to the Student CRUD & Local AI API!",
        "docs": "Open /docs to try all endpoints.",
    }


# --- Student CRUD Endpoints ---
@app.post("/students", status_code=201)
def create_student(student: StudentInput):
    conn = get_db()
    try:
        cursor = conn.execute(
            "INSERT INTO students (name, age, grade, email) VALUES (?, ?, ?, ?)",
            (student.name, student.age, student.grade, student.email),
        )
        conn.commit()
        new_id = cursor.lastrowid
        return {"id": new_id, **student.model_dump()}
    finally:
        conn.close()


@app.get("/students")
def get_all_students():
    conn = get_db()
    try:
        rows = conn.execute("SELECT * FROM students ORDER BY id").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


@app.get("/students/{student_id}")
def get_student(student_id: int):
    conn = get_db()
    try:
        row = conn.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Student not found")
        return dict(row)
    finally:
        conn.close()


@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentInput):
    conn = get_db()
    try:
        cursor = conn.execute(
            """
            UPDATE students
            SET name = ?, age = ?, grade = ?, email = ?
            WHERE id = ?
            """,
            (student.name, student.age, student.grade, student.email, student_id),
        )
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")
        return {"id": student_id, **student.model_dump()}
    finally:
        conn.close()


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    conn = get_db()
    try:
        cursor = conn.execute(
            "DELETE FROM students WHERE id = ?", (student_id,)
        )
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")
        return {"message": f"Student {student_id} deleted successfully"}
    finally:
        conn.close()


# --- Local Ollama AI Endpoints ---
def ask_ollama(prompt: str, model: str) -> str:
    """Send a prompt to the locally running Ollama server and return its reply."""
    payload = json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "stream": False,
        }
    ).encode("utf-8")

    req = request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with request.urlopen(req, timeout=120) as response:
            data = json.loads(response.read().decode("utf-8"))
            return data.get("response", "").strip()
    except error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise HTTPException(
            status_code=502,
            detail=f"Ollama returned an error ({exc.code}): {body}",
        )
    except (error.URLError, TimeoutError) as exc:
        raise HTTPException(
            status_code=503,
            detail=(
                "Could not connect to Ollama at http://localhost:11434. "
                f"Make sure Ollama is running. Error: {exc}"
            ),
        )
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=502,
            detail="Received an invalid JSON response from Ollama.",
        )


@app.post("/ai/ask")
def ask_ai(payload: AIQuestionInput):
    question = payload.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    prompt = question
    if payload.include_students:
        conn = get_db()
        try:
            rows = conn.execute("SELECT * FROM students ORDER BY id").fetchall()
            students = [dict(row) for row in rows]
        finally:
            conn.close()

        prompt = (
            "You are a helpful assistant for a student records database.\n"
            f"Current students (JSON): {json.dumps(students)}\n\n"
            f"Question: {question}"
        )

    answer = ask_ollama(prompt, payload.model)
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    conn = get_db()
    try:
        cursor = conn.execute(
            """
            INSERT INTO ai_history (question, answer, model, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (question, answer, payload.model, created_at),
        )
        conn.commit()
        history_id = cursor.lastrowid
    finally:
        conn.close()

    return {
        "id": history_id,
        "question": question,
        "answer": answer,
        "model": payload.model,
        "created_at": created_at,
    }


@app.get("/ai/history")
def get_ai_history():
    conn = get_db()
    try:
        rows = conn.execute(
            "SELECT id, question, answer, model, created_at FROM ai_history ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
