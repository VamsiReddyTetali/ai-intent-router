import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
import router

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    intent_data, response_text = router.process_request(request.message)
    
    return {
        "intent": intent_data["intent"],
        "confidence": intent_data["confidence"],
        "override": intent_data["override"],
        "response": response_text
    }

@app.get("/logs", response_class=FileResponse)
async def download_logs():
    file_path = "route_log.jsonl"
    if os.path.exists(file_path):
        return FileResponse(path=file_path, filename="route_log.jsonl", media_type="application/jsonlines")
    return {"error": "Log file not found. Make a request first."}

@app.get("/", response_class=HTMLResponse)
async def get_index():
    with open("static/index.html", "r") as f:
        return f.read()