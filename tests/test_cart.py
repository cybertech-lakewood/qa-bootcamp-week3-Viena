import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def get_available_product_id():
    """Fetch a currently available product from the API."""

    response = requests.get(
        f"{BASE_URL}/products",
        params={
            "page": 1,
            "per_page": 50
        },
        timeout=10
    )

    assert response.status_code == 200, (
        f"Could not retrieve products. Status: {response.status_code}"
    )

    data = response.json()

    # The API returns product records inside the data field.
    products = data.get("data", [])

    available_products = [
        product for product in products
        if product.get("in_stock") is True
        and product.get("id")
    ]

    assert available_products, (
        "No in-stock products with valid IDs were found."
    )

    selected_product = available_products[0]

    print(
        f"Selected product: {selected_product['name']} "
        f"| ID: {selected_product['id']}"
    )

    return selected_product["id"]


def test_adding_product_to_cart_works(cart):
    print("Cart ID:", cart)

    product_id = get_available_product_id()

    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": 1
        },
        timeout=10
    )

    assert add_response.status_code == 200, (
        f"Could not add product. "
        f"Status: {add_response.status_code}, "
        f"Response: {add_response.text}"
    )

    get_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert get_response.status_code == 200

    cart_data = get_response.json()
    cart_items = cart_data["cart_items"]

    assert any(
        item["product_id"] == product_id
        for item in cart_items
    )


def test_adding_product_without_quantity_is_rejected(cart):
    print("Cart ID:", cart)

    product_id = get_available_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id
        },
        headers={
            "Accept": "application/json"
        },
        timeout=10
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 422
    assert "quantity" in response.text.lower()
    assert "product_id" not in response.json().get("errors", {})