# Anvil Workout Generator API

This is a **Web Programming lab project** that provides a backend service for generating customized workout plans. Built with **FastAPI**, it processes user requests containing target muscle groups and available equipment to create a balanced workout routine.

## Features

- **Dynamic Workout Generation**: Creates workouts tailored to specific muscle groups (e.g., chest, back, legs).
- **Equipment Filtering**: Filters exercises based on the equipment the user has available (e.g., dumbbells, barbell, bodyweight).
- **External Data Integration**: Fetches exercise data from the Anvil external API.
- **Asynchronous Processing**: Uses FastAPI background tasks to handle workout generation efficiently.

## File Structure

- **`listener.py`**: The main application file. It defines the `/hook` endpoint that receives workout requests, fetches exercises, and generates the workout plan.
- **`main.py`**: A basic FastAPI entry point, likely for initial testing or alternative configuration.
- **`test_api.py`**: A Python script to test the `/hook` endpoint by sending a sample JSON payload.
- **`exercises.py`**: (Presumably) definitions or handling of exercise data structures.
- **`post_exercises_to_backend.py`**: Script for posting generated exercises to a backend service.
- **`*.json`**: Sample JSON files (`post_workout.json`, `request_for_workout.json`) showing data formats.

## Installation

1.  **Clone the repository** (if you haven't already).
2.  **Install dependencies**:
    You will need Python installed. Install the required packages using pip:

    ```bash
    pip install fastapi uvicorn httpx requests
    ```

## Usage

### 1. Run the Server

To start the workout generator service (using `listener.py`):

```bash
python -m uvicorn listener:app --reload
```

The server will start at `http://127.0.0.1:8000`.

### 2. Test the API

You can use the provided `test_api.py` script to send a test request:

```bash
python test_api.py
```

Or use `curl` or Postman to send a POST request to `http://localhost:8000/hook` with a JSON body:

```json
{
    "muscleGroups": ["chest", "triceps"],
    "equipment": ["dumbbells", "bench"],
    "exercises": 6
}
```

### 3. API Endpoints

-   **`POST /hook`**: Accepts a workout request and triggers the generation process in the background.
    -   **Input**: JSON with `muscleGroups` (list), `equipment` (list), and `exercises` (count).
    -   **Output**: `{"ok": True}` (The actual workout generation happens in the background and prints to the console).

-   **`GET /` & `POST /generate-workout`** (in `main.py`):
    -   Basic endpoints for testing the service status.
