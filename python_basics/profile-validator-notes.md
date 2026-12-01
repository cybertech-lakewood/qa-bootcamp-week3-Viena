## TypeScript to Python: Profile Validator

- **Profile shape:** TypeScript defines a `UserProfile` type with an ID, username, and optional settings. Python will represent each profile using a dictionary.
- **Three test users:** The same three users will be recreated in Python: one with notifications enabled, one without settings, and one with empty settings.
- **isNotified:** The TypeScript function will become `is_notified()` in Python, following Python's snake_case naming convention.
- **Missing data handling:** TypeScript uses optional chaining (`?.`) to prevent errors when settings or notifications are missing. Python will use dictionary `.get()` with a default empty dictionary to handle missing keys safely.
- **Boolean check:** The function should return `True` only when notifications is explicitly `True`; otherwise, it should return `False`.