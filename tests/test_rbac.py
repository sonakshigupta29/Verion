def test_unauthenticated_access(client):

    response = client.get("/auth/organizer-only")

    assert response.status_code == 401


def test_student_access(client, student_headers):

    response = client.get(
        "/auth/organizer-only",
        headers=student_headers
    )

    assert response.status_code == 403


def test_organizer_access(client, organizer_headers):

    response = client.get(
        "/auth/organizer-only",
        headers=organizer_headers
    )

    assert response.status_code == 200
    assert response.json()["role"] == "organizer"


