#to run: python test_api.py
import requests

# The URL of your local FastAPI server
url = "http://127.0.0.1:8000/generate-workout"

# This is the JSON object you are sending
data_to_send = {
    "muscleGroups": [
        "quads",
        "biceps",
        "triceps"
    ],
    "equipment": [
        "Pull-Up Bar"
    ],
    "exercises": "6"

}

# Sending the POST request
response = requests.post(url, json=data_to_send)

# Printing the JSON object you got back
print("Status Code:", response.status_code)
print("Response JSON:", response.json())