# to run: python -m uvicorn listener:app --reload
from fastapi import FastAPI, BackgroundTasks, Request
import httpx

app = FastAPI()

async def do_get(url: str, params: dict | None = None):
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(url, params=params)
        r.raise_for_status()
        return r.json() if "application/json" in r.headers.get("content-type", "") else r.text

async def process_event(payload: dict):
    # Example: call GET using something from the POST payload
    target_url = payload["target_url"]          # or build it from payload
    result = await do_get(target_url)
    # Next steps in your chain: store result, call backend, enqueue job, etc.
    print("GET result:", result)

@app.post("/hook")
async def hook(request: Request, background_tasks: BackgroundTasks):
    payload = await request.json()
    background_tasks.add_task(process_event, payload)
    return {"ok": True}
