def test_create_user_ok(client):
    payload = {
        "name": "Paul",
        "email": "pl@atu.ie",
        "age": 25,
        "student_id": "S1234567"
    }
    r = client.post("/api/users", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["name"] == "Paul"
    assert data["student_id"] == "S1234567"


def test_put_user(client):
    u = client.post("/api/users", json={
        "name": "John",
        "email": "john@example.com",
        "age": 20,
        "student_id": "S7654321"
    }).json()
    user_id = u["id"]

    updated = {
        "name": "John Updated",
        "email": "john2@example.com",
        "age": 21,
        "student_id": "S7654322"
    }
    resp = client.put(f"/api/users/{user_id}", json=updated)
    assert resp.status_code == 200
    assert resp.json()["name"] == "John Updated"


def test_patch_user(client):
    u = client.post("/api/users", json={
        "name": "Alice",
        "email": "alice@example.com",
        "age": 30,
        "student_id": "S9876543"
    }).json()
    user_id = u["id"]

    resp = client.patch(f"/api/users/{user_id}", json={"age": 31})
    assert resp.status_code == 200
    assert resp.json()["age"] == 31

