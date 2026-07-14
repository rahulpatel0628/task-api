# 📝 Task API

A simple RESTful **Task Management API** built with **FastAPI**. It demonstrates the four basic CRUD operations (Create, Read, Update, Delete) using **in-memory storage** (no database).

This project was created to learn backend fundamentals such as HTTP methods, REST APIs, request validation, status codes, query parameters, and automatic API documentation with Swagger UI.

> **Note:** Data is stored only in memory. Restarting the server resets all tasks.

---

# ✨ Features

- ✅ Create a task
- ✅ Get all tasks
- ✅ Get a task by ID
- ✅ Update a task
- ✅ Delete a task
- ✅ Health check endpoint
- ✅ Filtering (`done=true/false`)
- ✅ Search by title
- ✅ Pagination (`limit` & `offset`)
- ✅ Statistics endpoint
- ✅ Reset sample data
- ✅ Automatic Swagger UI documentation

---

# 🛠 Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic

---

# 📁 Project Structure

```
task-api/
│
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
├── .env
└── venv/
```

---

# 🚀 Installation

## 1. Clone the repository

```bash
git clone https://github.com/rahulpatel0628/task-api.git
cd task-api
```

## 2. Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

Run the server with:

```bash
uvicorn main:app --reload
```

The API will start at:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

# 📌 API Endpoints

| Method | Endpoint | Description | Success Status |
|---------|----------|-------------|----------------|
| GET | `/` | API information | 200 |
| GET | `/health` | Health check | 200 |
| GET | `/tasks` | Get all tasks | 200 |
| GET | `/tasks/{id}` | Get task by ID | 200 / 404 |
| POST | `/tasks` | Create a task | 201 |
| PUT | `/tasks/{id}` | Update a task | 200 / 400 / 404 |
| DELETE | `/tasks/{id}` | Delete a task | 204 / 404 |
| GET | `/stats` | Task statistics | 200 |
| POST | `/reset` | Reset sample tasks | 200 |

---

# 🔍 Query Parameters

The `/tasks` endpoint supports filtering, searching, and pagination.

| Query | Example | Description |
|-------|---------|-------------|
| `done` | `/tasks?done=true` | Return completed tasks |
| `search` | `/tasks?search=milk` | Search tasks by title |
| `limit` | `/tasks?limit=5` | Maximum number of tasks returned |
| `offset` | `/tasks?offset=10` | Skip the first N tasks |

You can combine them:

```
GET /tasks?done=false&search=buy&limit=5&offset=0
```

---

# 📊 Example Response

## GET /tasks

```json
[
  {
    "id": 1,
    "title": "Learn FastAPI",
    "done": false
  },
  {
    "id": 2,
    "title": "Build CRUD API",
    "done": false
  }
]
```

---

# 📈 Statistics Endpoint

```
GET /stats
```

Example Response

```json
{
  "total": 7,
  "done": 3,
  "open": 4
}
```

---

# 📄 Sample curl Output

```bash
curl -i http://127.0.0.1:8000/health
```

Output

```http
HTTP/1.1 200 OK
date: Tue, 14 Jul 2026 18:15:12 GMT
server: uvicorn
content-length: 15
content-type: application/json

{"status":"ok"}
```

---

# 📘 Swagger Documentation

FastAPI automatically generates interactive API documentation.

Open:

```
http://127.0.0.1:8000/docs
```

📸 **Swagger UI Screenshot**


```markdown
![Swagger UI](swagger.png)
```

---

# 🧪 Validation Rules

- Title cannot be empty.
- Unknown task ID returns **404 Not Found**.
- Invalid request body returns **400 Bad Request**.
- Successful task creation returns **201 Created**.
- Successful deletion returns **204 No Content**.

---

# 💾 In-Memory Storage

This project intentionally stores tasks in memory instead of using a database.

### Mortality Experiment

1. Create several new tasks.
2. Restart the FastAPI server.
3. Call `GET /tasks`.

The newly created tasks disappear after restarting because they exist only in the application's memory. When the server stops, all in-memory data is lost and the application starts again with the predefined sample tasks. This demonstrates why persistent databases are used in production applications.

---

# 👨‍💻 Author

**Rahul Patel**

- GitHub: https://github.com/rahulpatel0628
- LinkedIn: https://www.linkedin.com/in/rahulpatel0628

---

# 📄 License

This project is created at FlyrankAI as a Backend AI Engineer Intern.