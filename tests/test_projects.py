def test_put_project(client):
    # Create user
    user = client.post("/api/users", json={
        "name": "Bob",
        "email": "bob@example.com",
        "age": 22,
        "student_id": "S1111111"
    }).json()

    # Create project
    project = client.post("/api/projects", json={
        "name": "Old Project",
        "description": "before update",
        "owner_id": user["id"]
    }).json()

    updated = {
        "name": "New Project",
        "description": "updated desc",
        "owner_id": user["id"]
    }
    resp = client.put(f"/api/projects/{project['id']}", json=updated)
    assert resp.status_code == 200
    assert resp.json()["name"] == "New Project"
    assert resp.json()["description"] == "updated desc"


def test_patch_project(client):
    user = client.post("/api/users", json={
        "name": "Cara",
        "email": "cara@example.com",
        "age": 19,
        "student_id": "S2222222"
    }).json()

    project = client.post("/api/projects", json={
        "name": "Patch Test",
        "description": "old desc",
        "owner_id": user["id"]
    }).json()

    resp = client.patch(f"/api/projects/{project['id']}", json={"description": "new desc"})
    assert resp.status_code == 200
    assert resp.json()["description"] == "new desc"
