# 📚 Study Tracker API

A production-ready RESTful API for tracking study progress, journaling daily learning, and monitoring productivity metrics. Built with Flask, JWT authentication, and SQLite.

[![Python](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## Features

- **Secure JWT Authentication** - Register, login, and protected endpoints
- **Task Management** - Create, list, and track study tasks with completion status
- **Daily Journal** - Log learning insights with duplicate prevention
- **Progress Tracking** - Monthly statistics with completion rates and streak counting
- **User Isolation** - Complete data separation between users
- **Comprehensive Testing** - macOS-compatible end-to-end tests

## Quick Start

### Prerequisites
- Python 3.12+
- pip

### Installation
```bash
# Clone repository
git clone https://github.com/yourusername/study-tracker-api.git
cd study-tracker-api

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python init_db.py

# Run development server
python run.py

```

### The API will be available at http://localhost:5000

## API Endpoints

### Authentication
- **POST /api/auth/register** - Register new user
- **POST /api/auth/login** - Login and get JWT tokens
- **GET /api/auth/protected** - Test protected endpoint (requires token)

### Tasks
- **POST /api/tasks/** - Create new task (requires token)
- **GET /api/tasks/?date=YYYY-MM-DD** - Get tasks by due date (requires token)
- **PATCH /api/tasks/<id>/complete** - Toggle task completion (requires token)

### Journal
- **POST /api/journal/** - Create journal entry (requires token)
- **GET /api/journal/?date=YYYY-MM-DD** - Get journal entry by date (requires token)

### Progress 
- **GET /api/progress/monthly?month=YYYY-MM** - Get monthly stats (requires token)

## Example Usage

### Register a User
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","email":"alice@example.com","password":"secure123"}'
```

### Login and Get Token
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"secure123"}'
```

### Create a Task (with token)
```bash
curl -X POST http://localhost:5000/api/tasks/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Study Flask APIs","description":"Build RESTful endpoints","due_date":"2026-02-08"}'
```

### Get monthly progress (with token)
```bash
curl "http://localhost:5000/api/progress/monthly?month=2026-02" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Tools
- **Backend Framework:** Flask 3.0
- **Database:** SQLite (development), PostgreSQL-ready
- **Authentication:** JWT (Flask-JWT-Extended)
- **Password Security:** Werkzeug (scrypt hashing)
- **API Design:** RESTful with JSON responses
- **Testing:** macOS-compatible integration tests

## API Architecture
```bash
┌─────────────┐
│   Client    │
│  (Browser,  │
│   Postman)  │
└──────┬──────┘
       │
       │ HTTP/HTTPS
       ▼
┌─────────────────────────────────────┐
│         Flask Application           │
├─────────────────────────────────────┤
│  Authentication Layer (JWT)         │
│  ┌───────────────────────────────┐  │
│  │  /api/auth/register           │  │
│  │  /api/auth/login              │  │
│  │  /api/auth/protected          │  │
│  └───────────────────────────────┘  │
│                                     │
│  Task Management Layer              │
│  ┌───────────────────────────────┐  │
│  │  /api/tasks/ (POST, GET)      │  │
│  │  /api/tasks/<id>/complete     │  │
│  └───────────────────────────────┘  │
│                                     │
│  Journal Layer                      │
│  ┌───────────────────────────────┐  │
│  │  /api/journal/ (POST, GET)    │  │
│  └───────────────────────────────┘  │
│                                     │
│  Progress Layer                     │
│  ┌───────────────────────────────┐  │
│  │  /api/progress/monthly (GET)  │  │
│  └───────────────────────────────┘  │
└──────────────┬──────────────────────┘
               │
               │ SQLAlchemy ORM
               ▼
┌─────────────────────────────────────┐
│         Database (SQLite)           │
│  ┌───────────────────────────────┐  │
│  │  users                        │  │
│  │  tasks                        │  │
│  │  journal_entries              │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```