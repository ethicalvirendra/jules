from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List
import os
from .agents import get_all_agents

app = FastAPI(title="AI Sales Department API")

# Configure CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount the frontend directory as static files
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

class ChatMessage(BaseModel):
    message: str

@app.get("/")
def read_root():
    return FileResponse(os.path.join(frontend_dir, "index.html"))

@app.get("/api/agents")
def get_agents():
    agents = get_all_agents()
    return {"agents": [agent.get_info() for agent in agents]}

@app.get("/api/dashboard/stats")
def get_dashboard_stats():
    # Mock dashboard statistics
    return {
        "qualified_leads": 124,
        "calls_booked": 45,
        "show_rate_percent": 82,
        "completed_calls": 37,
        "deals_closed": 15,
        "revenue": "$150,000",
        "avg_deal_size": "$10,000"
    }

@app.post("/api/chat")
def ai_chat(chat_msg: ChatMessage):
    # Mock AI chat response
    user_message = chat_msg.message.lower()

    if "lead" in user_message:
        response = "Our SDR and BDR agents are currently processing 124 qualified leads. They will follow up automatically."
    elif "revenue" in user_message:
        response = "Current revenue sits at $150,000 with an average deal size of $10,000."
    elif "agent" in user_message:
        response = "We have a full team active: Director, Manager, Ops, BDR, SDR, AE, AM, and CSM."
    else:
        response = f"I am your 24/7 AI Chat Assistant. You said: '{chat_msg.message}'. How else can I help your sales pipeline today?"

    return {"reply": response}
