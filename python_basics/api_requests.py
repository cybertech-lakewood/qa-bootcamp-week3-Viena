
import requests

url = "https://api.practicesoftwaretesting.com/products"

response = requests.get(url, timeout=10)

data = response.json()

print("Status Code:", response.status_code)
print("Total Products:", data["total"])
