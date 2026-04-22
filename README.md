# ☁️ SaaS Backend Platform
This project is a simple backend system for a SaaS application built using FastAPI. It supports user management, role-based access, and subscription plans.

## 🔧 Features
* User registration and login
* Role-based access (Admin/User)
* Subscription plans (Free, Pro, Premium)
* Modular and scalable structure

## 🛠 Tech Stack
* Python
* FastAPI
* SQLAlchemy
* SQLite

## ▶️ How to Run
pip install -r requirements.txt
python -m uvicorn app.main:app --reload

## 📂 Project Structure
saas_backend/
│── app/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── schemas.py
│   ├── routers/
│── requirements.txt
│── README.md

