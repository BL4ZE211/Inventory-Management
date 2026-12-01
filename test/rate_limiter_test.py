import requests

url = "http://127.0.0.1:8000/api/v1/users/register"

data = {
    "name": "Test User",
    "email": "test123@gmail.com",
    "password": "Test@123"
}

for i in range(1, 8):
    response = requests.post(url, json=data)

    print(
        f"Request {i}: "
        f"Status Code = {response.status_code}"
    )