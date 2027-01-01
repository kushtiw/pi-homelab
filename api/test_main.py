import os

os.environ["SECRET_KEY"] = "test-key-only-used-by-the-tests-123456"

import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, create_engine

import main


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    SQLModel.metadata.create_all(test_engine)
    test_uploads = tmp_path / "uploads"
    test_uploads.mkdir()

    monkeypatch.setattr(main, "engine", test_engine)
    monkeypatch.setattr(main, "UPLOAD_DIR", test_uploads)
    yield TestClient(main.app)
    test_engine.dispose()


def upload(client):
    response = client.post("/files", files={"file": ("hello.txt", b"hi there", "text/plain")})
    assert response.status_code == 201
    return response.json()["id"]


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_upload_then_download(client):
    file_id = upload(client)
    response = client.get(f"/files/{file_id}")
    assert response.status_code == 200
    assert response.content == b"hi there"


def test_delete(client):
    file_id = upload(client)
    response = client.delete(f"/files/{file_id}")
    assert response.status_code == 204

    response = client.get(f"/files/{file_id}")
    assert response.status_code == 404

    response = client.get("/files")
    assert response.json() == []


def test_create_user(client):
    response = client.post("/users", json={"username": "alice", "password": "banana123"})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "username": "alice"}
    

def test_duplicate_username(client):
    details = {"username": "alice", "password": "banana123"}
    client.post("/users", json=details)
    response = client.post("/users", json=details)
    assert response.status_code == 409

def test_login(client):
    client.post("/users", json={"username": "alice", "password": "banana123"})
    response = client.post("/login", data={"username": "alice", "password": "banana123"})
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_wrong_password(client):
    client.post("/users", json={"username": "alice", "password": "banana123"})
    response = client.post("/login", data={"username": "alice", "password": "apple123"})
    assert response.status_code == 401
