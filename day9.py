import json,requests

students = {
        "name": "Alice",
        "age": 20, 
        "grade": "A"
    }
print(students["name"])
# Convert the dictionary to a JSON string
json_string = json.dumps(students)
print(json_string)

data = '{"name":"Pratap","age":25}'

python_data = json.loads(data)

print(python_data["name"])

response = requests.get("https://api.github.com")

print(response.status_code)
data = response.json()
print(data["current_user_url"])

dataa = {
    "name": "Pratap"
}

responsea = requests.post(
    "https://httpbin.org/post",
    json=dataa
)

print(responsea.json())