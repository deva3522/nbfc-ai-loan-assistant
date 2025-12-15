from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from agents.master_agent import MasterAgent
from models import ChatRequest, ChatResponse
import os

app = FastAPI(title="Loan Processing AI Agent")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

master_agent = MasterAgent()

@app.get("/")
async def root():
    return {"message": "Loan Processing AI Agent API is running"}

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    response = await master_agent.process_message(request.session_id, request.message)
    return response

@app.get("/api/download-sanction")
async def download_sanction(session_id: str):
    app_data = master_agent.get_application(session_id)
    if not app_data or not app_data.sanction_letter_path:
        raise HTTPException(status_code=404, detail="Sanction letter not found")
    
    return FileResponse(app_data.sanction_letter_path, media_type='application/pdf', filename=f"sanction_{session_id}.pdf")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
