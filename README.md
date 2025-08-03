# 💸 Expense Tracking App

A full-stack expense tracker built with **FastAPI (Backend)** and **Streamlit (Frontend)** to monitor and categorize personal finances.

---

## 📌 Features

- 📊 Dashboard for tracking expenses by category
- 🧾 Add, edit, and delete expenses
- 📅 Filter by date or category
- 🔐 Backend API powered by FastAPI
- 🧪 Test coverage using pytest

---

## 🛠️ Tech Stack

| Layer       | Technology         |
|-------------|--------------------|
| Backend     | FastAPI, Pydantic, Uvicorn |
| Frontend    | Streamlit  |
| Database    | SQLite / MySQL (configurable) |
| Testing     | pytest             |
| Others      | Python, Git        |

---

## 🚀 Getting Started

### Backend Setup (FastAPI)

```bash
# Step into backend folder
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run backend server
uvicorn main:app --reload

# Step into frontend folder
cd frontend

# Install dependencies if needed
pip install streamlit requests

# Run the Streamlit app
streamlit run app.py

🧪 Running Tests
cd backend
pytest tests/

📁 Project Structure
expense_tracking_app/
│
├── backend/
│   ├── main.py
│   ├── models/
│   ├── routes/
│   ├── database/
│   └── tests/
│
├── frontend/
│   └── app.py
│
├── .gitignore
├── README.md
└── requirements.txt


