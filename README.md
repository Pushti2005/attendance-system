# 📘 Student Attendance Management System (Django + FastAPI)

## 🚀 Overview
A full-stack attendance management system built using **Django (Frontend)** and **FastAPI (Backend API)** with SQLite database integration. The system allows adding students, marking attendance, generating reports, charts, and exporting PDF reports.

---

## 🏗️ Architecture

---

## ⚙️ Tech Stack
- Django (Frontend)
- FastAPI (Backend APIs)
- SQLite (Database)
- Chart.js (Data Visualization)
- ReportLab (PDF Generation)
- Python Requests (API Communication)

---

## ✨ Features
- Add Students
- Mark Attendance (Present/Absent)
- Attendance Percentage Calculation
- Monthly Attendance Report
- Search Students
- Interactive Charts (Chart.js)
- Export Attendance Report as PDF
- REST API integration between Django & FastAPI

---

## 📊 API Endpoints (FastAPI)
- `GET /attendance/{student_id}` → Get attendance percentage
- `GET /docs` → Swagger API documentation

---

## ▶️ How to Run

### 1. Clone Repository
git clone https://github.com/YOUR_USERNAME/attendance-system.git


### 2. Setup Django
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


### 3. Run FastAPI
cd fastapi_backend
uvicorn main:app --reload --port 8001