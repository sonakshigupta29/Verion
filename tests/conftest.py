""" Contains shared pytest fixtures and configuration """

import os

import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from sqlalchemy import select
from app.models.users import User

from app.main import app
from app.core.database import get_db
from app.models import Base

load_dotenv()

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")

if not TEST_DATABASE_URL:
    raise ValueError("TEST_DATABASE_URL is not set")

if make_url(TEST_DATABASE_URL).database != "verion_test_db":
    raise ValueError("Tests must use verion_test_db")


test_engine = create_engine(
    TEST_DATABASE_URL,
    pool_pre_ping=True
)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False
)


@pytest.fixture(scope="function")
def db_session():

    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    try:
        yield db

    finally:
        db.close()
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture(scope="function")
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.pop(get_db, None)

# Registered student fixture
@pytest.fixture
def registered_student(client):

    student = {
        "name": "Test Student",
        "email": "test@example.com",
        "password": "TestPassword123"
    }

    response = client.post(
        "/auth/register",
        json=student
    )

    assert response.status_code == 201

    return student


# Student authentication fixture
@pytest.fixture
def student_headers(client, registered_student):

    response = client.post(
        "/auth/login",
        json={
            "email": registered_student["email"],
            "password": registered_student["password"]
        }
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }


# Organizer authentication fixture
@pytest.fixture
def organizer_headers(
    client,
    db_session,
    registered_student
):

    user = db_session.scalar(
        select(User).where(
            User.email == registered_student["email"]
        )
    )

    assert user is not None

    user.role = "organizer"
    db_session.commit()

    response = client.post(
        "/auth/login",
        json={
            "email": registered_student["email"],
            "password": registered_student["password"]
        }
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }