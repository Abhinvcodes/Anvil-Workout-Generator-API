#to run: python test_api.py
#test the listener hook
import requests

# The URL of your local FastAPI server
url = "http://localhost:8000/hook"

#This is the JSON object i'll be receiving from springboot backend
payload = {
    "muscleGroups": ["quads", "biceps", "triceps"],
    "equipment": ["dumbbells", "barbell", "ez bar", "bench"], 
    "exercises": "6"
}

# Sending the POST request
response = requests.post(url, json=payload)

# Printing the JSON object you got back
print("Status Code:", response.status_code)
print("Response JSON:", response.json())