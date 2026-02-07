from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_v1_users():
    assert client.get("/api/v1/users/").status_code == 200

# def test_v2_users():
#     assert client.get("/api/v2/users/").status_code == 200

# def test_v3_users():
#     assert client.get("/api/v3/users/").status_code == 200
