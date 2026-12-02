user1 = {
    "id": 1,
    "username": "viena",
    "settings": {
        "notifications": True
    }
}

user2 = {
    "id": 2,
    "username": "Maria"
}

user3 = {
    "id": 3,
    "username": "Sky",
    "settings": {}
}

def is_notified(user):
    if user.get("settings", {}).get("notifications") is True:
        return True
    else:
        return False


print("User 1:", is_notified(user1))
print("User 2:", is_notified(user2))
print("User 3:", is_notified(user3))    