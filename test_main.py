import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base
from main import app, get_db


# Use a temporary in-memory database for tests.
test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine,
)


def override_get_db():
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_test_database():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "My API is running"}


def test_about():
    response = client.get("/about")

    assert response.status_code == 200
    assert response.json() == {"message": "This is my first REST API"}


def test_item_crud():
    response = client.post(
        "/items",
        json={"name": "Notebook", "price": 4.5},
    )
    assert response.status_code == 201
    item_id = response.json()["id"]

    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Notebook"

    response = client.patch(
        f"/items/{item_id}",
        json={"price": 5.25},
    )
    assert response.status_code == 200
    assert response.json()["price"] == 5.25

    response = client.put(
        f"/items/{item_id}",
        json={"name": "Notebook", "price": 6.0},
    )
    assert response.status_code == 200
    assert response.json()["price"] == 6.0

    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 200

    response = client.get(f"/items/{item_id}")
    assert response.status_code == 404


def test_rejects_negative_price():
    response = client.post(
        "/items",
        json={"name": "Notebook", "price": -1},
    )

    assert response.status_code == 422


def test_rejects_blank_name():
    response = client.post(
        "/items",
        json={"name": "", "price": 4.5},
    )

    assert response.status_code == 422

def test_item_search_and_price_filters():
    client.post(
        "/items",
        json={"name": "Notebook", "price": 6.0},
    )
    client.post(
        "/items",
        json={"name": "Pen", "price": 2.5},
    )

    response = client.get(
        "/items?search=note&min_price=5&max_price=10"
    )

    assert response.status_code == 200
    assert response.json() == [
        {"id": 1, "name": "Notebook", "price": 6.0}
    ]