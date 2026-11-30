from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from .agents import Orchestrator
from .config import APP_NAME

ROOT = Path(__file__).resolve().parent.parent
app = FastAPI(title=APP_NAME, version="1.0.0", description="Multi-agent public welfare assistance prototype")
orchestrator = Orchestrator()

class AnalyzeRequest(BaseModel):
    message: str = Field(default="", max_length=8000)
    profile: dict = Field(default_factory=dict)

@app.get("/api/health")
def health():
    return {"status": "ok", "app": APP_NAME}

@app.get("/api/schemes")
def schemes():
    from .schemes import SCHEMES
    return [{"id": s["id"], "name": s["name"], "description": s["description"], "url": s["url"]} for s in SCHEMES]

@app.post("/api/analyze")
def analyze(req: AnalyzeRequest):
    return orchestrator.run(req.message, req.profile)

app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

@app.get("/")
def home():
    return FileResponse(ROOT / "static" / "index.html")
