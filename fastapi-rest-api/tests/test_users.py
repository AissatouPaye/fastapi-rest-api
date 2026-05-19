from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

# Use in-memory SQLite for tests
TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "status" in response.json()


def test_create_user():
    response = client.post("/api/v1/users/", json={
        "name": "Aissatou",
        "email": "aissatou@orange.sn"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "aissatou@orange.sn"
    assert data["name"] == "Aissatou"
    assert "id" in data


def test_get_users():
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_user_not_found():
    response = client.get("/api/v1/users/9999")
    assert response.status_code == 404


def test_update_user():
    # Create first
    create_resp = client.post("/api/v1/users/", json={
        "name": "Test User",
        "email": "testupdate@orange.sn"
    })
    user_id = create_resp.json()["id"]

    # Update
    response = client.put(f"/api/v1/users/{user_id}", json={"name": "Updated Name"})
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Name"


def test_delete_user():
    create_resp = client.post("/api/v1/users/", json={
        "name": "To Delete",
        "email": "delete@orange.sn"
    })
    user_id = create_resp.json()["id"]

    response = client.delete(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
