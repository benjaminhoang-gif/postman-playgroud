import requests, json

BASE_URL = "https://jsonplaceholder.typicode.com"
response = requests.get(f"{BASE_URL}/users/", timeout=10)

print("Status Code:", response.status_code)
data = response.json()
print("Type of Data:", type(data))
#print("Data:", json.dumps(data, indent=4))
print("Name:", data[0]["name"])
print("Email:", data[0]["email"])
print("Company Name:", data[0]["company"]["name"])


assert response.status_code == 200
assert "name" in data[0]
assert "@" in data[0]["email"]

print("All checks passed.")
