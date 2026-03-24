# 📚 The City Library — Management System

> A full-stack Library Management System built with **FastAPI** (backend) and **React + Vite** (frontend), developed as part of Syam.

---

## 🗂️ Project Structure

```
pandas/
├── lib_api/          # FastAPI backend
│   ├── app/
│   │   ├── models/       # SQLAlchemy ORM models
│   │   ├── routers/      # FastAPI route handlers
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── services/     # Business logic layer
│   │   ├── database.py   # Async DB engine & session
│   │   ├── main.py       # FastAPI app entry point
│   │   └── seed.py       # Database seeder
│   ├── alembic/          # Database migrations
│   ├── requirements.txt  # Python dependencies
│   ├── alembic.ini
│   └── .env              # Environment variables (not committed)
│
└── lib_frontend/     # React + Vite frontend
    ├── src/
    │   ├── api.js          # Axios API service layer
    │   ├── components/     # Reusable UI components
    │   ├── pages/          # Page-level components
    │   ├── App.jsx         # Root + Router
    │   └── index.css       # Global styles
    ├── package.json
    └── vite.config.js
```

---

## 🚀 Tech Stack

### Backend
| Tool | Purpose |
|---|---|
| **FastAPI** | REST API framework |
| **SQLAlchemy 2 (async)** | ORM with async support |
| **PostgreSQL + asyncpg** | Primary database |
| **Alembic** | Schema migrations |
| **Pydantic v2** | Data validation & serialization |
| **Uvicorn** | ASGI server |

### Frontend
| Tool | Purpose |
|---|---|
| **React 18 + Vite** | UI framework & build tool |
| **React Router v6** | Client-side routing |
| **Axios** | HTTP client |
| **Tailwind CSS v4** | Utility-first styling |
| **Lucide React** | Icon library |

---

## ⚙️ Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 14+

---

## 🛠️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/city-library.git
cd city-library
```

### 2. Backend Setup (`lib_api/`)

```bash
cd lib_api

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate      # macOS/Linux
# venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and set your DATABASE_URL
```

**.env file format:**
```env
DATABASE_URL=postgresql+asyncpg://USER:PASSWORD@localhost:5432/city_lib_alembic
```

```bash
# Create the PostgreSQL database
createdb city_lib_alembic

# Run database migrations
alembic upgrade head

# Seed initial data (optional)
python -m app.seed

# Start the backend server
uvicorn app.main:app --reload
```

Backend runs at: **http://localhost:8000**
Interactive API docs: **http://localhost:8000/docs**

---

### 3. Frontend Setup (`lib_frontend/`)

```bash
cd lib_frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

Frontend runs at: **http://localhost:5173**

---

## 📡 API Reference

Base URL: `http://localhost:8000/api/v1`

### Books
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/books` | List all books (filter by `title`, `author`, `genre`) |
| `GET` | `/books/{id}` | Get book by ID |
| `POST` | `/books` | Create a new book |
| `PUT` | `/books/{id}` | Update a book |
| `DELETE` | `/books/{id}` | Delete a book |

### Members
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/members` | List all members |
| `GET` | `/members/{id}` | Get member by ID |
| `POST` | `/members` | Register a new member |

### Loans
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/loans` | List loans (filter by `member_id`, `status`) |
| `GET` | `/loans/{id}` | Get loan with full book/member details |
| `POST` | `/loans` | Create a new loan |
| `PATCH` | `/loans/{id}/return` | Return a book |
| `POST` | `/loans/refresh-statuses` | Recalculate overdue statuses & fines |

### Stats
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/stats/librarian` | Overdue loans, total fines, max days overdue |
| `GET` | `/stats/member/{id}` | Per-member active loans, fines owed |

---

## 🖥️ Application Pages

| Page | Route | Description |
|---|---|---|
| **Dashboard** | `/` | Librarian stats overview + refresh quick action |
| **Book Catalog** | `/books` | Search, filter by genre, add new books |
| **Member List** | `/members` | All members + add new member |
| **Member Portal** | `/members/:id` | Member stats, loan history, borrow & return |
| **Loan Management** | `/loans` | All loans with overdue/fine tracking + return action |

---

## 🏛️ Business Rules

- A book can only be borrowed if `available_copies > 0`
- A member cannot have two active loans for the same book (409 Conflict)
- `days_overdue` and `fine_owed` are **computed by the backend** from `due_date` → never calculated on the frontend
- Email addresses must end with `@email.com`
- Book `total_copies` must be ≥ 1
- Loan statuses: `active` → `overdue` (auto-updated) → `returned`

---

## 🗄️ Database Schema

```
books        — id, title, author, genre, isbn, total_copies, available_copies
members      — id, name, email
loans        — id, book_id, member_id, due_date, returned_date, status, fine_per_day
```

---

## 📁 Key Files

| File | Purpose |
|---|---|
| `lib_api/app/main.py` | FastAPI app, CORS config, router registration |
| `lib_api/app/schemas/loan.py` | Pydantic schema with `@computed_field` for fines |
| `lib_api/app/seed.py` | Seeder for demo data |
| `lib_frontend/src/api.js` | Centralized Axios API service |
| `lib_frontend/src/pages/MemberPortal.jsx` | Borrow + return with 409/400 error handling |
| `lib_frontend/src/components/LoanRow.jsx` | Return action + fine display |

---

## 🔐 Environment Variables

| Variable | Description | Example |
|---|---|---|
| `DATABASE_URL` | Async PostgreSQL connection string | `postgresql+asyncpg://user:pass@localhost:5432/city_lib_alembic` |

> ⚠️ **Never commit your `.env` file to GitHub.** Add it to `.gitignore`.

---

## 📄 License

MIT License — feel free to use for educational purposes.

---

## 👨‍💻 Author

Built as part of **Syam** — Full Stack Web Development with FastAPI & React.
