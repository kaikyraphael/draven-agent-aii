from __future__ import annotations
from typing import Optional, Any, Dict, List
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime
import uuid

class TaskStatus(str, Enum):
    pending = "pending"
    running = "running"
    completed = "completed"
    failed = "failed"
    blocked = "blocked"

def now_ts() -> str:
    return datetime.utcnow().isoformat() + "Z"

class TaskResult(BaseModel):
    success: bool
    output: Optional[str] = None
    errors: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)

class Task(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    project_id: str
    title: str
    description: Optional[str] = None
    agent: Optional[str] = None
    model: Optional[str] = None
    status: TaskStatus = TaskStatus.pending
    created_at: str = Field(default_factory=now_ts)
    started_at: Optional[str] = None
    completed_at: Optional[str] = None
    result: Optional[TaskResult] = None
    error: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)

class Project(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    status: str = "active"
    memory_namespace: Optional[str] = None
    budget: Optional[Dict[str, Any]] = None
    permissions: Optional[Dict[str, Any]] = None

class ModelDescriptor(BaseModel):
    id: str
    name: str
    provider: str
    tags: List[str] = []
    cost_tier: str = "free"
    metadata: Dict[str, Any] = Field(default_factory=dict)

class ExecutionContext(BaseModel):
    request_id: str
    project: Project
    user_id: Optional[str] = None
    env: Dict[str, Any] = Field(default_factory=dict)
