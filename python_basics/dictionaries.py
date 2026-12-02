user = {
    "name": "Viena",
    "role": "QA Engineer",
    "experience": 2
}

print(user["name"])
print(user["role"])
print(user["experience"])

print(user.get("country"))
print(user.get("country", "Kenya"))

print(user.get("country") is None)
print(user.get("experience") is None)

user["role"] = "QA Automation Engineer"
user["country"] = "Kenya"

print(user)

print(user.keys())
print(user.values())
print(user.items())

if "email" in user:
    print("Email exists")
else:
    print("Email is missing")