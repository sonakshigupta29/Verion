""" Contains authentication test cases """

# Successful registration
def test_register(client):

    response = client.post(
        "/auth/register",
        json={
            "name": "Test Student",
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["email"] == "test@example.com"
    assert data["role"] == "student"
    assert "id" in data
    assert "password_hash" not in data
    assert "password" not in data


# Successful login
def test_login(client, registered_student):

    response = client.post(
        "/auth/login",
        json={
            "email": registered_student["email"],
            "password": registered_student["password"]
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


# Incorrect password
def test_wrong_password(client, registered_student):

    response = client.post(
        "/auth/login",
        json={
            "email": registered_student["email"],
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401
    assert "access_token" not in response.json()


# Invalid JWT
def test_invalid_token(client):

    response = client.get(
        "/auth/me",
        headers={
            "Authorization": "Bearer invalid_token"
        }
    )

    assert response.status_code == 401

# successful protected profile test 
def test_get_current_user(client, student_headers):

    response = client.get(
        "/auth/me",
        headers=student_headers
    )

    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"
    assert response.json()["role"] == "student"