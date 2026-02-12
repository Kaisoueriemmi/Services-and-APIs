from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Inventory API is running!"}

def test_create_product():
    response = client.post(
        "/products",
        json={"name": "Test Item", "quantity": 10, "price": 99.99},
    )
    # Note: This might fail if DB isn't clean or available in test environment without mocking
    # For a simple student lab, we assume docker environment is up
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Item"
    assert "id" in data
