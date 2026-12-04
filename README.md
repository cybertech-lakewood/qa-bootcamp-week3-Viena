# QA Bootcamp: Week 3

This repository contains my Week 3 QA Bootcamp exercises, covering SQL data-quality checks, Python fundamentals, API testing, database testing, chatbot testing, and customer-support agent testing.

## What's in here

| Folder | What's included |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop. |
| `sql/` | SQL queries and data-quality checks. |
| `python_basics/` | Python practice scripts covering dictionaries, functions, conditionals, and API requests. |
| `src/` | Application code under test, including the chatbot, customer-support agent, and profile validator. |
| `tests/` | Automated pytest tests for the project. |
| `experiments/` | Exploratory chatbot tests kept separate from the main regression suite. |

## Environment setup

Python 3.9 or newer is required.

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows using Git Bash:

```bash
source venv/Scripts/activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

The project dependencies are:

- `pytest==8.4.2`
- `requests==2.32.5`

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

## Week 3 Day 13: Automated Testing

### Test file coverage

| Test file | Coverage |
|---|---|
| `test_pytest_basics.py` | Basic assertions and parameterized tests. |
| `test_profile_validator.py` | Notification checks, including missing settings and keys. |
| `test_api.py` | Products API status code and response data validation. |
| `test_cart.py` | Adding a product to a cart and rejecting requests with missing quantity. |
| `test_shop_data.py` | Database integrity checks for customer references and duplicate customer emails. |
| `test_capstone_database.py` | Database checks for valid product values, positive order-item quantities, and valid order-item references. |
| `test_setup.py` | Project and test environment setup checks. |
| `conftest.py` | Shared fixtures for cart setup and cleanup and database test support. |

### API test reliability

The API and cart tests depend on the external Practice Software Testing API.

- Product IDs can become unavailable, causing cart requests to return 404.
- API requests and cart cleanup can experience connection or timeout errors.

These external API and test-data reliability concerns are different from the intentional database findings.

## Week 3 Day 14: Chatbot and Agent Testing

Added automated tests for chatbot rules and a mock customer-support agent.

| Test file | Coverage |
|---|---|
| `test_agent.py` | Checks the support agent's tool selection, arguments, order statuses, and number of steps. |
| `test_capstone_ai.py` | Checks chatbot return-policy responses and safe customer-support agent behaviour. |
| `experiments/test_chatbot_rules.py` | Explores chatbot responses against stated return-policy rules. |
| `experiments/test_chatbot_similarity.py` | Experiments with chatbot response similarity checks. |

## Week 3 Day 15: Making the Test Suite Honest

### 1. Failure classification

Reviewed the initial failing tests and classified the findings before deciding what action to take.

| Failure category | Finding | Action |
|---|---|---|
| AI agent defects | The agent incorrectly attempts to refund a delivered order and changes an order during a status lookup. Other checks expose related tool-selection and argument issues. | Retained the tests and marked the affected known defects as expected failures. |
| Database defects | Invalid order-item quantities, orders referencing missing customers, and duplicate customer emails. | Retained the data-quality assertions and marked the known defects as expected failures. |
| Experimental chatbot check | Some hammer return-policy answer variants omit the unused and original-packaging conditions. | Moved the exploratory check to `experiments/test_chatbot_returns.py`. |
| Test-writing mistakes | None identified during the failure review. | No test-writing corrections were required from that review. |

### 2. Expected