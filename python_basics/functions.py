def greet(name):
    return f"Hello, {name}"


message = greet("Viena")
print(message)

def calculate_total(price, quantity):
    return price * quantity

total = calculate_total(40, 300)
print(total)

def greet_user(name="Host"):
    return f"Welcome, {name}!"


print(greet_user())
print(greet_user("Viena"))

def check_stock(stock):
    if stock > 0:
        return "In stock"
    elif stock == 0:
        return "Out of stock"
    else:
        return "Invalid stock value"


print(check_stock(10))
print(check_stock(0))
print(check_stock(-3))

def validate_quantity(quantity):
    if quantity >= 1:
        return "Valid quantity"
    
    else:
        return "Invalid quantity"

print(validate_quantity(5))
print(validate_quantity(0))
print(validate_quantity(-2))    