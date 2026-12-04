
import pytest


@pytest.mark.xfail(
    reason=(
        "Known database defect: three orders reference customer IDs "
        "that do not exist in the customers table. Identified using "
        "a LEFT JOIN query."
    ),
    strict=True,
)
def test_every_order_has_a_customer(db):
    query = """
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c
            ON c.id = o.customer_id
        WHERE c.id IS NULL;
    """

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} orders without matching customers"
    )


@pytest.mark.xfail(
    reason=(
        "Known database defect: four customer records share duplicate "
        "email addresses. Identified using GROUP BY and HAVING COUNT(*) > 1."
    ),
    strict=True,
)
def test_no_customers_share_an_email(db):
    query = """
        SELECT *
        FROM customers
        WHERE email IN (
            SELECT email
            FROM customers
            WHERE email IS NOT NULL
            GROUP BY email
            HAVING COUNT(*) > 1
        )
    """

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} customer records with duplicate emails"
    )
