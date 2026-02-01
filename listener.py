# to run: python -m uvicorn listener:app --reload
#GET workout data using muscle groups
#run algo to generate workout
#post workout
from fastapi import FastAPI, BackgroundTasks, Request
import httpx
import json
import random

app = FastAPI()

#get all the exercises with that muscle group
async def get_exercises(muscleGroups: list[str]):
    base = "https://anvil-production-d229.up.railway.app/exercise/muscleGroup/"
    exercises = {}

    async with httpx.AsyncClient(timeout=10) as client:
        #grab exercises of that muscle group
        for muscle in muscleGroups:
            url = base + muscle
            resp = await client.get(url)
            exercises[muscle] = resp.json()

    if not exercises:
        print("no exercises found")
        return {}

    return exercises

#generate workout based on exercises and user requirements
def generate_workout(payload: dict, all_exercises: dict):
    muscle_groups = payload["muscleGroups"]
    user_equipment = [eq.lower() for eq in payload.get("equipment", [])]  # Normalize to lowercase
    num_exercises = int(payload.get("exercises", 6))
    
    num_muscles = len(muscle_groups)
    
    # Calculate exercises per muscle group (min 1, max 2)
    base_per_muscle = max(1, min(2, num_exercises // num_muscles))
    extra = num_exercises - (base_per_muscle * num_muscles)
    
    selected_exercises = []
    equipment_set = set()
    
    for i, muscle in enumerate(muscle_groups):
        # Get exercises for this muscle group
        muscle_exercises = all_exercises.get(muscle, [])
        
        if not isinstance(muscle_exercises, list):
            continue
        
        # Filter by user equipment - only include exercises where user has ALL required equipment
        if user_equipment:
            filtered = []
            for exercise in muscle_exercises:
                exercise_equipment = [eq.lower() for eq in exercise.get("equipment", [])]
                # Include if no equipment needed OR user has ALL required equipment
                if not exercise_equipment or all(eq in user_equipment for eq in exercise_equipment):
                    filtered.append(exercise)
            
            # If no exercises match, include bodyweight exercises only
            if not filtered:
                for exercise in muscle_exercises:
                    if not exercise.get("equipment", []):
                        filtered.append(exercise)
            
            muscle_exercises = filtered
        
        # Skip if no exercises available for this muscle
        if not muscle_exercises:
            print(f"⚠️ No exercises available for {muscle} with your equipment")
            continue
        
        # Determine how many to pick for this muscle (1 or 2)
        count = base_per_muscle
        if extra > 0 and i < extra:
            count = min(2, count + 1)
        count = min(count, len(muscle_exercises), 2)  # max 2 per muscle
        count = max(count, 1) if muscle_exercises else 0  # min 1 per muscle
        
        # Randomly select exercises
        picked = random.sample(muscle_exercises, min(count, len(muscle_exercises)))
        
        for exercise in picked:
            selected_exercises.append(exercise.get("name", "Unknown"))
            for eq in exercise.get("equipment", []):
                equipment_set.add(eq)
    
    # Build output in post_workout.json format
    workout = {
        "id": random.randint(1, 10000),
        "name": f"{' & '.join(muscle_groups)} workout",
        "muscleGroups": muscle_groups,
        "equipment": list(equipment_set) if equipment_set else ["Bodyweight"],
        "exercise": selected_exercises,
        "numOfExercises": len(selected_exercises)
    }
    
    return workout

#getting the exercises from the database
async def process_event(payload: dict):
    #extract the muscle groups
    muscle_groups = payload["muscleGroups"]
    #get the exercises related to those muscle groups
    result = await get_exercises(muscle_groups)
    
    #generate the workout
    workout = generate_workout(payload, result)
    
    print("\n" + "=" * 50)
    print("GENERATED WORKOUT")
    print("=" * 50)
    print(json.dumps(workout, indent=4))
    print("=" * 50 + "\n")
    
    return workout

#this function receives a post request from the backend (request_for_workout.json)
@app.post("/hook")
async def hook(request: Request, background_tasks: BackgroundTasks):
    payload = await request.json()
    background_tasks.add_task(process_event, payload)
    return {"ok": True}
