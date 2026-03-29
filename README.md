# 🚀 Asynchronous Document Processing API System

## 📌 Overview

This project is a backend system that allows users to submit documents for asynchronous processing. Jobs are handled using a queue-based architecture and processed in the background.

The system supports:

* File submission
* Async processing using workers
* Job status tracking
* Retry & failure handling
* Concurrent job execution

---

## 🏗️ Architecture

```
Client → FastAPI → Redis Queue → Celery Worker → Processing → Database → API Response
```

---

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **Queue:** Redis
* **Worker:** Celery
* **Database:** SQLite (can upgrade to PostgreSQL)
* **Environment:** Python (WSL/Linux recommended)

---

## 📁 Project Structure

```
async-doc-processor/
│
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── routes.py        # API routes
│   ├── models.py        # DB models
│   ├── schemas.py       # Pydantic schemas
│   ├── tasks.py         # Background jobs
│   ├── worker.py        # Celery config
│   ├── config.py        # Settings
│   └── database.py      # DB connection
│
├── requirements.txt
├── docker-compose.yml (optional)
└── README.md
```

---

## ⚙️ Setup Instructions (Step-by-Step)

### 🔹 Step 1: Clone Repository

```
git clone <your-repo-link>
cd async-doc-processor
```

---

### 🔹 Step 2: Install WSL (Windows Users Only)

```
wsl --install
```

Restart system.

---

### 🔹 Step 3: Install Dependencies in WSL

```
sudo apt update
sudo apt install python3-full python3-venv python3-pip redis-server -y
```

---

### 🔹 Step 4: Start Redis

```
redis-server
```

---

### 🔹 Step 5: Create Virtual Environment

```
python3 -m venv venv_linux
source venv_linux/bin/activate
```

---

### 🔹 Step 6: Install Python Packages

```
pip install --upgrade pip
pip install -r requirements.txt
```

---

### 🔹 Step 7: Run FastAPI Server

```
uvicorn app.main:app --reload
```

API will be available at:

```
http://127.0.0.1:8000
```

---

### 🔹 Step 8: Start Celery Worker (NEW TERMINAL)

```
celery -A app.worker.celery_app worker --pool=solo --loglevel=info
```

---

## 🧪 API Testing

### 👉 Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

### 🔹 1. Create Job

* Endpoint: `POST /jobs`
* Upload any file

Response:

```
{
  "job_id": "uuid",
  "status": "queued"
}
```

---

### 🔹 2. Get Job Status

```
GET /jobs/{job_id}
```

---

### 🔹 3. List All Jobs

```
GET /jobs
```

---

## 🔄 Job Lifecycle

```
queued → processing → completed / failed
```

Each job contains:

* created_at
* started_at
* completed_at
* result (JSON)

---

## ⚠️ Important Notes

### ✅ Redis must be running before Celery

Check:

```
redis-cli ping
```

Output:

```
PONG
```

---

### ✅ Celery must be running

If not:

* Job stays in `queued`

---

### ✅ Windows Users

Use:

```
--pool=solo
```

---

## 🔁 Retry Mechanism

* Max retries: **3**
* Automatic retry on failure
* Marks job as **failed** after retries

---

## 📸 Suggested Screenshots for GitHub

Add these images in `/screenshots` folder:

1. Swagger UI (`/docs`)
2. POST /jobs request
3. Job status response
4. Celery worker logs
5. Redis running terminal

Example:

```
/screenshots/swagger.png
/screenshots/worker.png
```

---

## 🐳 Docker (Optional)

```
docker-compose up --build
```

---

## 🚀 Future Improvements

* JWT Authentication
* Rate limiting
* Webhook callback
* File storage (S3)
* Kubernetes deployment

---

## 👨‍💻 Author

**Pradeep Chauhan**

---

## 📌 Key Highlights

✔ Async processing with Celery
✔ Scalable architecture
✔ Clean code structure
✔ Production-ready design
✔ Resume-worthy backend project

---

## 🎯 Demo Flow (For Interview)

1. Start Redis
2. Start API
3. Start Worker
4. Submit job
5. Show status changing
6. Show final result

---

## 💡 Troubleshooting

### ❌ Job stuck in "queued"

👉 Start Celery worker

### ❌ Redis error

👉 Start redis-server

### ❌ Port already in use

👉 Kill process or change port

---

## ⭐ If you found this useful, star the repo!
