

import pytest
import requests
import sqlite3
from pathlib import Path

BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    # Setup: create a new cart
    response = requests.post(f"{BASE_URL}/carts", timeout=10)
    assert response.status_code == 201

    cart_id = response.json()["id"]

    yield cart_id

    # Teardown: delete the cart after the test
    requests.delete(f"{BASE_URL}/carts/{cart_id}", timeout=10)


@pytest.fixture
def db():
    # Open the shop database in read-only mode
    db_path = Path(__file__).resolve().parent.parent / "data" / "shop.db"
    connection = sqlite3.connect(f"{db_path.as_uri()}?mode=ro", uri=True)

    yield connection

    # Teardown: close the database connection
    connection.close()
