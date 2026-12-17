# Library Book Borrowing System

A simple Library Book Borrowing System built using Python and FastAPI. It helps manage books, library members, and book borrowing and returning operations.

## Features

### 1. Book Management
- Add new books.
- View all available books.
- Search books by title or author.
- Get book details using Book ID.
- Prevent duplicate ISBN entries.
- Track total and available copies.

### 2. Member Management
- Register new library members.
- View all registered members.
- Get member details using Member ID.
- Validate member email addresses.

### 3. Borrowing Management
- Allow members to borrow books.
- Check book availability before borrowing.
- Limit each member to a maximum of 3 active borrowings.
- Prevent borrowing the same book twice at the same time.
- Set the due date to 14 days after borrowing.

### 4. Returning Management
- Allow members to return borrowed books.
- Update available book copies after returning.
- Calculate late fees at ₹10 per overdue day.
- Maintain borrowing history.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Pytest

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
├── requirements.txt
├── .env
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd library_management
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named:

```text
library_management_db
```

Create a `.env` file in the project root and add your database connection:

```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/library_management_db
TEST_DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/library_management_test
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

Make sure the test database `library_management_test` is also created before running automated tests.

### 5. Run the Application

```bash
uvicorn app.main:app --reload
```

The application runs at:

```text
http://127.0.0.1:8000
```

### 6. Open Swagger API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

You can test the API endpoints using Swagger UI.

## Automated Testing

This project uses Pytest for automated API testing.

Run the tests using:

```bash
python -m pytest -v
```

The tests cover book management, member management, borrowing, returning, due dates, and late fees.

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

## Author

Developed as part of the Associate Software Engineer technical assessment.
