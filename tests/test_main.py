# import pytest
# from fastapi.testclient import TestClient
# from app.main import app

# client = TestClient(app)


# def test_read_root():
#     response = client.get("/")
#     assert response.status_code == 200
#     assert response.json() == {"message": "Hello World"}


# def test_read_item():
#     response = client.get("/items/42")
#     assert response.status_code == 200
#     assert response.json() == {"item_id": 42}


# def test_create_item():
#     item_data = {
#         "name": "Test Item",
#         "description": "A test item",
#         "price": 10.99,
#         "tax": 1.5
#     }
#     response = client.post("/items/", json=item_data)
#     assert response.status_code == 200
#     data = response.json()
#     assert data["name"] == "Test Item"
#     assert data["price"] == 10.99


# @pytest.mark.asyncio
# async def test_async_example():
#     """Example of async test if needed"""
#     assert True

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, StaticPool
from sqlalchemy.orm import sessionmaker
from app.main import app, Base, get_db
import pytest

# Setup the TestClient
client = TestClient(app)

# Setup the in-memory SQLite database for testing
DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False,
    },
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Dependency to override the get_db dependency in the main app
def override_get_db():
    database = TestingSessionLocal()
    yield database
    database.close()


app.dependency_overrides[get_db] = override_get_db


def test_create_item():
    response = client.post(
        "/items", json={"name": "Test Item", "description": "This is a test item"}
    )
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["name"] == "Test Item"
    assert data["description"] == "This is a test item"
    assert "id" in data


def test_read_item():
    # Create an item
    response = client.post(
        "/items", json={"name": "Test Item", "description": "This is a test item"}
    )
    assert response.status_code == 200, response.text
    data = response.json()
    item_id = data["id"]

    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["name"] == "Test Item"
    assert data["description"] == "This is a test item"
    assert data["id"] == item_id


def test_update_item():
    # Create an item first
    create_response = client.post(
        "/items", json={"name": "Original Item", "description": "Original description"}
    )
    assert create_response.status_code == 200, create_response.text
    item_id = create_response.json()["id"]
    
    # Update the item
    response = client.put(
        f"/items/{item_id}",
        json={"name": "Updated Item", "description": "This is an updated item"},
    )
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["name"] == "Updated Item"
    assert data["description"] == "This is an updated item"
    assert data["id"] == item_id


def test_delete_item():
    # Create an item first
    create_response = client.post(
        "/items", json={"name": "Item to Delete", "description": "This will be deleted"}
    )
    assert create_response.status_code == 200, create_response.text
    item_id = create_response.json()["id"]
    
    # Delete the item
    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["id"] == item_id
    
    # Try to get the deleted item
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 404, response.text


@pytest.fixture(autouse=True)
def setup_database():
    # Create tables before each test
    Base.metadata.create_all(bind=engine)
    yield
    # Drop tables after each test
    Base.metadata.drop_all(bind=engine)



