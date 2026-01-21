# to run: python -m uvicorn listener:app --reload
#GET workout data using muscle groups
#run algo to generate workout
#post workout
from fastapi import FastAPI, BackgroundTasks, Request
import httpx

app = FastAPI()

#get all the exercises with that muscle group
async def get_exercises(muscleGroups: list[str]):
    base = "https://anvil-production-d229.up.railway.app/exercise/"
    exercises = []

    async with httpx.AsyncClient(timeout=10) as client:
        for muscle in muscleGroups:
            url = base + muscle
            resp = await client.get(url)   # resp is an HTTPX Response [web:139]
            exercises.append(resp.json())  # store JSON body (if API returns JSON)

    if not exercises:
        print("no exercises found")
        return []

    return exercises

#getting the exercises from the database
async def process_event(payload: dict):
    #extract the muscle groups
    target_url = payload["muscleGroups"]
    #get the exercises related to those muscle groups
    result = await get_exercises(target_url)
    # Next steps in your chain: store result, call backend, enqueue job, etc.
    print("GET result:", result)

#this function receives a post request from the backend (request_for_workout.json)
@app.post("/hook")
async def hook(request: Request, background_tasks: BackgroundTasks):
    payload = await request.json()
    background_tasks.add_task(process_event, payload)
    return {"ok": True}
