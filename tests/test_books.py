
def test_add_book(client):
    response = client.post("/books/", json={
        "bookId": 101,
        "title": "Python Basics",
        "author": "John",
        "isbn": "ISBN1010001",
        "totalCopies": 5
    })

    assert response.status_code == 201
    assert response.json()["bookId"] == 101
    assert response.json()["totalCopies"] == 5
    assert response.json()["availableCopies"] == 5


def test_list_books(client):
    client.post("/books/", json={
        "bookId": 102,
        "title": "FastAPI Guide",
        "author": "David",
        "isbn": "ISBN1020001",
        "totalCopies": 3
    })

    response = client.get("/books/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_search_books(client):
    client.post("/books/", json={
        "bookId": 103,
        "title": "Python Programming",
        "author": "Robert",
        "isbn": "ISBN1030001",
        "totalCopies": 2
    })

    response = client.get("/books/search?search_text=python")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Python Programming"


def test_invalid_book(client):
    response = client.post("/books/", json={
        "bookId": 104,
        "title": "Invalid Book",
        "author": "John",
        "isbn": "ISBN1040001",
        "totalCopies": 0
    })

    assert response.status_code == 422
