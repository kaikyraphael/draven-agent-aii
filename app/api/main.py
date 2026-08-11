from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from ..orchestrator import Orchestrator

app = FastAPI(title="Draven Agent AI (MVP)")

orchestrator = Orchestrator()

class RequestIn(BaseModel):
    project_id: str
    prompt: str
    user_id: str | None = None

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/v1/requests")
def create_request(req: RequestIn):
    try:
        report = orchestrator.submit_request(req.project_id, req.prompt, req.user_id)
        return {"request_id": report["request_id"], "status": "completed", "plan": report["plan"], "tasks": report["tasks"]}
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.get("/api/v1/requests/{request_id}")
def get_request(request_id: str):
    r = orchestrator.get_request(request_id)
    if not r:
        raise HTTPException(status_code=404, detail="Request not found")
    return r

@app.get("/api/v1/projects")
def list_projects():
    return [p.dict() for p in orchestrator.projects.list()]

@app.get("/api/v1/projects/{project_id}")
def get_project(project_id: str):
    try:
        p = orchestrator.projects.get(project_id)
        return p.dict()
    except KeyError:
        raise HTTPException(status_code=404, detail="Project not found")

@app.get("/api/v1/tasks/{task_id}")
def get_task(task_id: str):
    t = orchestrator.tasks.get(task_id)
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    return t.dict()
