# to run: python -m uvicorn listener:app --reload
#GET workout data using muscle groups
#run algo to generate workout
#post workout
from fastapi import FastAPI, BackgroundTasks, Request
import httpx
import json

app = FastAPI()

#get all the exercises with that muscle group
async def get_exercises(muscleGroups: list[str]):
    base = "https://anvil-production-d229.up.railway.app/exercise/muscleGroup/"
    exercises = []

    async with httpx.AsyncClient(timeout=10) as client:
        #grab exercises of that muscle group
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
    
    print("\n" + "=" * 50)
    print("WORKOUT GENERATION REQUEST")
    print("=" * 50)
    print(f"Muscle Groups: {', '.join(target_url)}")
    print("-" * 50)
    
    for i, muscle_exercises in enumerate(result):
        print(f"\n📌 {target_url[i].upper()}")
        print("-" * 30)
        if isinstance(muscle_exercises, list):
            for exercise in muscle_exercises:
                name = exercise.get("name", "Unknown")
                difficulty = exercise.get("difficulty", "N/A")
                equipment = exercise.get("equipment", [])
                print(f"  • {name}")
                print(f"    Difficulty: {difficulty}")
                print(f"    Equipment: {', '.join(equipment) if equipment else 'None'}")
        else:
            print(json.dumps(muscle_exercises, indent=4))
    
    print("\n" + "=" * 50 + "\n")

#this function receives a post request from the backend (request_for_workout.json)
@app.post("/hook")
async def hook(request: Request, background_tasks: BackgroundTasks):
    payload = await request.json()
    background_tasks.add_task(process_event, payload)
    return {"ok": True}
