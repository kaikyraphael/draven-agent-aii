from pydantic import BaseModel

class RequestIn(BaseModel):
    project_id: str
    prompt: str
    user_id: str | None = None
