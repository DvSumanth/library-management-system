
from datetime import date, timedelta


def create_book(client):
    client.post("/books/", json={
        "bookId": 301,
        "title": "Python Testing",
        "author": "John",
        "isbn": "ISBN3010001",
        "totalCopies": 5
    })


def create_member(client):
    client.post("/members/", json={
        "memberId": 401,
        "name": "Test Member",
        "email": "test401@example.com"
    })


def test_borrow_book(client):
    create_book(client)
    create_member(client)

    response = client.post("/borrowings/", json={
        "bookId": 301,
        "memberId": 401
    })

    assert response.status_code == 201
    assert response.json()["bookId"] == 301
    assert response.json()["memberId"] == 401
    assert response.json()["isReturned"] is False

    book = client.get("/books/301")
    assert book.json()["availableCopies"] == 4


def test_due_date_is_14_days(client):
    create_book(client)
    create_member(client)

    response = client.post("/borrowings/", json={
        "bookId": 301,
        "memberId": 401
    })

    borrow_date = date.fromisoformat(response.json()["borrowDate"])
    due_date = date.fromisoformat(response.json()["dueDate"])

    assert (due_date - borrow_date).days == 14


def test_return_book_and_late_fee(client):
    create_book(client)
    create_member(client)

    borrowing = client.post("/borrowings/", json={
        "bookId": 301,
        "memberId": 401
    })

    borrowing_data = borrowing.json()
    due_date = date.fromisoformat(borrowing_data["dueDate"])
    return_date = due_date + timedelta(days=3)

    response = client.put(
        f"/borrowings/{borrowing_data['borrowingId']}/return",
        json={"returnDate": return_date.isoformat()}
    )

    assert response.status_code == 200
    assert response.json()["isReturned"] is True
    assert response.json()["lateFee"] == 30

    book = client.get("/books/301")
    assert book.json()["availableCopies"] == 5


def test_borrowing_history(client):
    create_book(client)
    create_member(client)

    borrowing = client.post("/borrowings/", json={
        "bookId": 301,
        "memberId": 401
    })

    assert borrowing.status_code == 201

    response = client.get("/borrowings/member/401/history")

    assert response.status_code == 200
    assert len(response.json()) == 1
