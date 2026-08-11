from .core.types import Project
from typing import Dict

class ProjectRegistry:
    def __init__(self):
        self._projects: Dict[str, Project] = {}
        self._init_default()

    def _init_default(self):
        self.register(Project(id="draven-finance", name="Draven Finance", description="Finance product"))
        self.register(Project(id="draven-acai", name="Draven Açaí", description="Food business"))

    def register(self, project: Project):
        self._projects[project.id] = project

    def get(self, project_id: str) -> Project:
        if project_id not in self._projects:
            raise KeyError(f"Project {project_id} not found")
        return self._projects[project_id]

    def list(self):
        return list(self._projects.values())
