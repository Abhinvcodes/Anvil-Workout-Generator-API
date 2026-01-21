#to run: python test_api.py

import requests

# The URL of your local FastAPI server
url = "https://anvil-production-d229.up.railway.app/exercise"

# This is the JSON object i'll be receiving after get req from springboot
data_to_send = {
    "name": "push-ups",
    "muscleGroup": "chest",
    "equipment": [
      "pull-up bar"
    ],
    "difficulty": 4,
    "imageUrl": "https://example.com/dips.png"
}

# Sending the POST request
response = requests.post(url,data=data_to_send)

# Printing the JSON object you got back
print("Status Code:", response.status_code)
print("Response JSON:", response.json())