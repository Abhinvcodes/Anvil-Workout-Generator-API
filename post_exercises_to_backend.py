# code to push all the exercises in exercises.py to the backend
#to run: python post_exercises_to_backend.py
import requests
from exercises import exercises

url = "https://anvil-production-d229.up.railway.app/exercise"

for exercise in exercises:
  # Sending the POST request
  response = requests.post(url,json=exercise)
  print(f"Exercise: {exercise['name']}")
  print(f"Status Code: {response.status_code}")
  print(f"Response: {response.json()}")
  print("-" * 40)