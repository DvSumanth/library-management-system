# Library Book Borrowing System

A backend-driven Library Book Borrowing System developed using **Python and FastAPI**. The application manages books, library members, borrowing operations, and book returns with PostgreSQL database integration.

The application is deployed on **Render** and provides RESTful APIs that can be tested through Swagger UI.

## Live Application

- **Backend API:** https://library-management-system-dgae.onrender.com
- **Swagger API Documentation:** https://library-management-system-dgae.onrender.com/docs
- **GitHub Repository:** https://github.com/DvSumanth/library-management-system

## Features

### 1. Book Management
- Add new books.
- View all registered books.
- Search books by title or author.
- Retrieve book details using Book ID.
- Prevent duplicate ISBN entries.
- Track total and available book copies.

### 2. Member Management
- Register new library members.
- View all registered members.
- Retrieve member details using Member ID.
- Validate member email addresses.

### 3. Borrowing Management
- Allow registered members to borrow books.
- Check book availability before borrowing.
- Limit each member to a maximum of 3 active borrowings.
- Prevent borrowing the same book twice simultaneously.
- Automatically set the due date to 14 days after borrowing.

### 4. Returning Management
- Allow members to return borrowed books.
- Automatically update available book copies.
- Calculate late fees at ₹10 per overdue day.
- Maintain borrowing history.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM and database operations |
| Pydantic | Data validation |
| Alembic | Database migrations |
| Pytest | Automated testing |
| Uvicorn | ASGI server |
| Render | Cloud deployment |
| Git & GitHub | Version control |

## Project Structure

```text
library_management/
│
├── app/
│   ├── models/
│   ├── schemas/
│   ├── repositories/
│   ├── services/
│   ├── routers/
│   ├── database.py
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── tests/
│   ├── conftest.py
│   ├── test_books.py
│   ├── test_members.py
│   └── test_borrowing.py
│
├── alembic/
│   └── versions/
│
├── alembic.ini
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/DvSumanth/library-management-system.git
cd library-management-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create two PostgreSQL databases:

```sql
CREATE DATABASE library_management_db;
CREATE DATABASE library_management_test;
```

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/library_management_db

TEST_DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/library_management_test
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

### 5. Run Database Migrations

Apply the database migrations using Alembic:

```bash
alembic upgrade head
```

### 6. Start the Application

```bash
uvicorn app.main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

### 7. Access Swagger Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

You can explore and test the API endpoints using Swagger UI.

## Automated Testing

This project uses Pytest for automated API testing.

Run all tests:

```bash
python -m pytest -v
```

The tests cover:
- Book management.
- Member registration.
- Borrowing operations.
- Returning books.
- Due date calculations.
- Late fee calculations.

## API Endpoints

| Module | Method | Endpoint |
|---|---|---|
| Books | POST | `/books/` |
| Books | GET | `/books/` |
| Books | GET | `/books/search?search_text=python` |
| Books | GET | `/books/{book_id}` |
| Members | POST | `/members/` |
| Members | GET | `/members/` |
| Members | GET | `/members/{member_id}` |
| Borrowing | POST | `/borrowings/` |
| Borrowing | PUT | `/borrowings/{borrowing_id}/return` |
| Borrowing | GET | `/borrowings/member/{member_id}/active` |
| Borrowing | GET | `/borrowings/member/{member_id}/history` |

## Deployment

The FastAPI backend is deployed on **Render**, with PostgreSQL used as the production database.

- Backend hosting: Render Web Service.
- Database hosting: Render PostgreSQL.
- Database schema management: Alembic.
- API testing: Swagger UI.

The production database is separate from the local development database.

## Security

- Database credentials are configured using environment variables.
- Sensitive `.env` files should not be committed to GitHub.
- Use `.env.example` to document required environment variables without exposing credentials.

## Author

**Sumanth D V**

Python Backend Developer | FastAPI | PostgreSQL | REST APIs

GitHub: https://github.com/DvSumanth

LinkedIn: https://www.linkedin.com/in/dega-venkata-sumanth/

Developed as part of the Associate Software Engineer technical assessment.
