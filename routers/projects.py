from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/projects", tags=["projects"])


class Project(BaseModel):
    id: int
    name: str
    source: str
    link: str | None = None
    description: str


class ProjectCreate(BaseModel):
    name: str
    source: str
    link: str | None = None
    description: str


@router.get("/")
async def get_projects() -> list[Project]:
    return [Project(id=key, **value) for key, value in projects.items()]


@router.post("/")
async def create_project(project: ProjectCreate) -> Project:
    project_id = len(projects)
    entity = project.model_dump()
    projects[project_id] = entity
    return Project(id=project_id, **entity)


@router.get("/{project_id}")
async def get_project(project_id: int) -> Project:
    entity = projects[project_id]
    return Project(**entity)


@router.put("/{project_id}")
async def update_project(project_id: int, project: Project) -> Project:
    entity = project.model_dump()
    projects[project_id - 1] = entity
    return entity


@router.delete("/{project_id}")
async def delete_project(project_id: int):
    del projects[project_id - 1]
    return {"message": f"Project {project_id} deleted"}


projects = {
    1: {"name": "generic-marketplace", "source": "https://github.com/Mikkkkkkkk/generic-marketplace", "link": None,
        "description": "A backend for a generic marketplace.", },
    2: {"name": "cat-accouts-api", "source": "https://github.com/Mikkkkkkk/cat-accouts-api", "link": None,
        "description": "An backend for a hypothetical cat social network.", }}
