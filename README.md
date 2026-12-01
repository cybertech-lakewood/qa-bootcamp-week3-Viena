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