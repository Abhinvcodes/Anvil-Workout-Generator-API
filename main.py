# to run: python -m uvicorn main:app --reload
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Define the structure of the JSON you expect to receive
class WorkoutPlan(BaseModel):
    muscleGroups: list[str]
    equipment: list[str]
    exercises: int

@app.post("/generate-workout")
async def process_workout(plan: WorkoutPlan):
    # Logic example: Accessing the data
    num_muscles = len(plan.muscleGroups)

    return {
        "status": "success",
        "message": f"You are targeting {num_muscles} muscle groups with {plan.exercises} exercises.",
        "received_data": plan
    }

# Fixes the 404 at the home page
@app.get("/")
async def read_root():
    return {"message": "Welcome! Go to /docs to test the API."}

# Fixes the 405 (Allows you to visit the URL in a browser)
@app.get("/generate-workout")
async def process_data_get():
    return {"message": "Please use a POST request to send data to this endpoint."}