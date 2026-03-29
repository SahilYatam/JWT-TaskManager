# ✅ JWT Task Manager (Backend)

A backend service built with FastAPI that provides secure authentication and task management using JWT-based session handling.

---

## 🧠 Overview

This service implements a task management system where users can securely register, authenticate, and manage their personal tasks.

The architecture follows a clean separation of concerns with structured modules for routes, services, schemas, and core utilities.

---
🔗 **Live Project:**
https://jwt-taskmanager-frontend.vercel.app
---

## ⚙️ Key Features

* 🔐 JWT-based authentication with refresh token support
* 👤 User authentication (signup, login, logout)
* ✅ Full CRUD operations for tasks
* 🔄 Token refresh mechanism
* 🧩 Structured backend with validation and service layers
* ⚡ Built using modern Python tooling (`uv`)

---

## 🏗️ Project Structure

```bash id="bq9p3k"
JWT-TaskManager/
 ├── core/
 │    ├── config.py
 │    ├── cookies.py
 │    ├── dependencies.py
 │    ├── exception_handlers.py
 │    └── security.py
 ├── db/
 ├── models/
 ├── routes/
 ├── schemas/
 ├── services/
 ├── main.py
 ├── pyproject.toml
```

---

## 🔌 API Documentation

### 🔗 Base URL

```bash id="i8zq2n"
http://localhost:8000/api/v1
```

---

## 🔐 Auth Routes

```bash id="y8n1dx"
GET    /auth/me
POST   /auth/signup
POST   /auth/login
POST   /auth/refresh-token
POST   /auth/logout
```

---

## 📝 Todo Routes

```bash id="a4l2pm"
POST   /todo/create
PATCH  /todo/update/{todo_id}
PATCH  /todo/mark-complete/{todo_id}
DELETE /todo/{todo_id}
GET    /todo/
```

---

## 🔐 Authentication Flow

1. User signs up or logs in
2. Server issues JWT tokens
3. Access token is used for protected routes
4. Refresh token is used to generate new access tokens
5. Logout invalidates session

---

## ⚙️ Environment Variables

Create a `.env` file:

```env id="3ot7p1"
DATABASE_URL=your_postgresql_url
SECRET_KEY=your_secret_key
DEBUG=True
ALLOWED_ORIGINS=http://localhost:5173
```

---

## 🛠️ Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* JWT Authentication
* uv (Python package manager)

---

## ⚙️ Setup Instructions

```bash id="w9o3ke"
# Clone repo
git clone https://github.com/SahilYatam/JWT-TaskManager

cd JWT-TaskManager

# Install dependencies (using uv)
uv sync

# Run server
uv run python main.py
```

---

## 📌 Future Improvements

* Implement pagination for tasks
* Add task categories and priorities

