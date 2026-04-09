def test_register_success(client):
    res = client.post("/register", json={
        "name": "Saadh",
        "email": "saadh@test.com",
        "password": "123456"
    })
    assert res.status_code == 200
    assert res.json()["message"] == "Registered successfully"


def test_register_duplicate_email(client):
    user = {
        "name": "Saadh",
        "email": "dup@test.com",
        "password": "123456"
    }

    client.post("/register", json=user)
    res = client.post("/register", json=user)

    assert res.status_code == 400
    assert res.json()["detail"] == "Email already exists"


def test_register_missing_fields(client):
    res = client.post("/register", json={
        "email": "test@test.com"
    })
    assert res.status_code == 422  # validation error


def test_login_success(client):
    user = {
        "name": "Test",
        "email": "login@test.com",
        "password": "123456"
    }

    client.post("/register", json=user)

    res = client.post("/login", json=user)

    assert res.status_code == 200
    assert "access_token" in res.json()


def test_login_user_not_found(client):
    res = client.post("/login", json={
        "email": "nouser@test.com",
        "password": "123456",
        "name": "x"
    })

    assert res.status_code == 404
    assert res.json()["detail"] == "User not found"


def test_login_wrong_password(client):
    user = {
        "name": "Test",
        "email": "wrong@test.com",
        "password": "123456"
    }

    client.post("/register", json=user)

    res = client.post("/login", json={
        "email": "wrong@test.com",
        "password": "wrongpass",
        "name": "Test"
    })

    assert res.status_code == 400
    assert res.json()["detail"] == "Wrong password"