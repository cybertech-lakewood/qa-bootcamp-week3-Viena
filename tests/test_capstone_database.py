
import pytest


@pytest.mark.xfail(
    reason=(
        "Known database defect: four order_items records have quantities "
        "below 1. Identified by querying the order_items table."
    ),
    strict=True,
)
def test_order_item_quantities_are_positive(db):
    query = """
        SELECT *
        FROM order_items
        WHERE quantity < 1;
    """

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} order items with quantities below 1: "
        f"{violations}"
    )


@pytest.mark.parametrize(
    "column",
    ["price", "stock"]
)
def test_product_values_are_nonnegative(db, column):
    query = f"""
        SELECT *
        FROM products
        WHERE {column} < 0;
    """

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} products with negative {column}: "
        f"{violations}"
    )


@pytest.mark.parametrize(
    "foreign_key, parent_table",
    [
        ("order_id", "orders"),
        ("product_id", "products"),
    ]
)
def test_order_items_reference_existing_records(
    db, foreign_key, parent_table
):
    query = f"""
        SELECT oi.*
        FROM order_items oi
        LEFT JOIN {parent_table} parent
            ON oi.{foreign_key} = parent.id
        WHERE parent.id IS NULL;
    """

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} order items with invalid "
        f"{foreign_key} references"
    )
