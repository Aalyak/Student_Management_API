import requests

BASE_URL = "http://127.0.0.1:5000/students"

# 1️⃣ Add a student (POST)
data = {"name": "Aalya", "age": 22, "course": "B.Tech"}
r = requests.post(BASE_URL, json=data)
print("POST:", r.json())

# 2️⃣ Get all students (GET)
r = requests.get(BASE_URL)
print("GET all:", r.json())

# 3️⃣ Get one student (GET)
r = requests.get(BASE_URL + "/1")
print("GET one:", r.json())

# 4️⃣ Update student (PUT)
update_data = {"name": "Aalya Updated", "age": 23, "course": "CSE"}
r = requests.put(BASE_URL + "/1", json=update_data)
print("PUT:", r.json())

# 5️⃣ Delete student (DELETE)
r = requests.delete(BASE_URL + "/1")
print("DELETE:", r.json())
