
def test_add_member(client):
    response = client.post("/members/", json={
        "memberId": 201,
        "name": "Sumanth",
        "email": "sumanth201@example.com"
    })

    assert response.status_code == 201
    assert response.json()["memberId"] == 201
    assert response.json()["name"] == "Sumanth"


def test_list_members(client):
    client.post("/members/", json={
        "memberId": 202,
        "name": "Rahul",
        "email": "rahul202@example.com"
    })

    response = client.get("/members/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_member(client):
    client.post("/members/", json={
        "memberId": 203,
        "name": "Arun",
        "email": "arun203@example.com"
    })

    response = client.get("/members/203")

    assert response.status_code == 200
    assert response.json()["memberId"] == 203
    assert response.json()["email"] == "arun203@example.com"


def test_invalid_member_email(client):
    response = client.post("/members/", json={
        "memberId": 204,
        "name": "Test User",
        "email": "invalid-email"
    })

    assert response.status_code == 422
