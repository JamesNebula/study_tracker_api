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