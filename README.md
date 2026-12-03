# QA Bootcamp: Week 3

This repository contains my Week 3 QA Bootcamp exercises, including SQL data-quality checks, Python fundamentals, and safe handling of missing data.

## What's in here

| Folder | What's included |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop. |
| `sql/` | SQL queries and data-quality checks. |
| `python_basics/` | Python practice scripts covering dictionaries, functions, and conditionals. |
| `src/` | Code under test, including the chatbot, customer-support agent, and profile validator. |
| `tests/` | Pytest tests for the project. |

## Week 3 Day 12: SQL and Python

### 1. SQL practice

Practised SQL queries involving:
- Selecting and filtering records.
- Counting records.
- Grouping and aggregating data.
- Using `JOIN` and `LEFT JOIN`.
- Identifying customers without orders.

### 2. SQL data-quality checks

Created `sql/data-quality.sql` with five checks:

| Check | Finding |
|---|---|
| Invalid customer references | 3 orders reference nonexistent customers. |
| Duplicate customer emails | 4 customer records across 2 duplicate email groups. |
| Invalid order item quantities | 4 records have quantities below 1. |
| Negative product stock | No products have negative stock. |
| Orders without order items | 2 orders have no associated order items. |

These checks help identify data-integrity issues that may not be visible through the application interface.

### 3. Python fundamentals

Created practice scripts in `python_basics/`:

- `dictionaries.py`: Dictionary creation, accessing values, `.get()`, and handling missing keys.
- `functions.py`: Functions, parameters, return values, and default arguments.
- `conditionals.py`: Using `if`, `elif`, and `else`.
- `profile-validator-notes.md`: Notes comparing TypeScript and Python concepts.

### 4. Python profile validator

Created `src/profile_validator.py` to recreate the Week 2 TypeScript profile validator in Python.

The `is_notified(user)` function:
- Returns `True` when notifications is explicitly `True`.
- Returns `False` when settings are missing.
- Returns `False` when notifications are missing.
- Uses dictionary `.get()` to safely handle missing keys.

Run it with:

```bash
python src/profile_validator.py
```

Expected output:

```text
User 1: True
User 2: False
User 3: False
```

## Environment setup

Python 3.9 or newer is required.

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

## Week 3 Day 13: Automated Testing

### Running the tests

Activate the virtual environment and install dependencies:

```bash
source venv/Scripts/activate
pip install -r requirements.txt
```

Run the complete test suite:

```bash
pytest -v
```

Run only the 15 passing tests, excluding the two database checks”:

```bash
pytest -v --ignore=tests/test_shop_data.py
```

### Test file coverage

| Test file | Coverage |
|---|---|
| `test_pytest_basics.py` | Basic assertions and parameterized tests. |
| `test_profile_validator.py` | Notification checks, including missing settings and keys. |
| `test_api.py` | Products API status code and response data validation. |
| `test_cart.py` | Adding a product to a cart and rejecting requests with missing quantity. |
| `test_shop_data.py` | Database integrity checks for customer references and duplicate customer emails. |
| `conftest.py` | Shared fixtures for cart setup/cleanup and read-only SQLite database access. |


### Database test findings

The two tests in `test_shop_data.py` expose existing data-quality violations:

- `test_every_order_has_a_customer`: Finds 3 orders referencing nonexistent customers.
- `test_no_customers_share_an_email`: Finds 4 customer records across 2 duplicate email groups.

These failures are intentional findings. The assertions are retained to expose the existing data-integrity issues rather than modify the database to make the tests pass.

### API test reliability

The API and cart tests depend on the external Practice Software Testing API.

- Product IDs can become unavailable, causing cart requests to return 404.
- API requests and cart cleanup can experience connection or timeout errors.

These are external API and test-data reliability concerns, not the intentional database findings.

### Test execution results

An earlier full run reported 15 passed and 2 failed.

A subsequent run reported 13 passed, 4 failed, and 1 error. The additional failures involved API timeouts and an unavailable product ID.

The two database failures remained consistent across both runs.

## Week 3 Day 14: Chatbot and Agent Testing

### Regression tests and experiments

Added automated tests for chatbot rules and a mock customer-support agent.

- `tests/test_agent.py`: Checks the support agent's tool selection, arguments, order statuses, and number of steps.
- `experiments/test_chatbot_rules.py`: Tests chatbot responses against the stated return-policy rules.
- `experiments/test_chatbot_similarity.py`: Experiments with chatbot response similarity checks.

### Running the tests

Run the regression tests in `tests/`:

```bash
pytest
```

Run today's chatbot experiments:

```bash
pytest experiments/
```

The tests check expected behaviour and help identify incorrect tool calls, arguments, and responses.