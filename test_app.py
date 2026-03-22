import pytest
from app import app


@pytest.fixture
def client():
    app.testing = True
    return app.test_client()


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_get_inventory(client):
    response = client.get("/inventory")
    assert response.status_code == 200
    assert type(response.get_json()) == list


def test_get_single_item(client):
    response = client.get("/inventory/1")
    assert response.status_code == 200
    assert response.get_json()["id"] == 1


def test_add_item(client):
    new_item = {
        "product_name": "Test Product",
        "brand": "Test Brand",
        "price": 1.99,
        "stock": 10,
        "barcode": "1111111111111",
        "ingredients_text": "test ingredients"
    }

    response = client.post("/inventory", json=new_item)
    assert response.status_code == 201
    assert response.get_json()["product_name"] == "Test Product"


def test_update_item(client):
    update_data = {
        "price": 9.99
    }

    response = client.patch("/inventory/1", json=update_data)
    assert response.status_code == 200
    assert response.get_json()["price"] == 9.99


def test_delete_item(client):
    response = client.delete("/inventory/2")
    assert response.status_code == 200