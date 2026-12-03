
import pytest


def test_addition():
    result = 2 + 3
    assert result == 5


def test_product_details():
    product_name = "Pliers"
    price = 15.50
    in_stock = True

    assert product_name == "Pliers"
    assert price > 0
    assert in_stock is True


@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (5, 5, 10),
    (10, 0, 10),
    (-2, 2, 0),
])
def test_addition_with_different_values(a, b, expected):
    assert a + b == expected
