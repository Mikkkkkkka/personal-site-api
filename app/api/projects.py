from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/projects", tags=["projects"])


class Project(BaseModel):
    id: int
    name: str
    source: str
    link: str | None = None
    description: str


class ProjectsPage(BaseModel):
    data: list[Project]


class ProjectCreate(BaseModel):
    name: str
    source: str
    link: str | None = None
    description: str


@router.get("/")
def get_projects() -> ProjectsPage:
    projects = [Project(id=key, **value) for key, value in projects_repo.items()]
    return ProjectsPage(data=projects)


@router.post("/")
def create_project(project: ProjectCreate) -> Project:
    project_id = len(projects_repo) + 1
    entity = project.model_dump()
    projects_repo[project_id] = entity
    return Project(id=project_id, **entity)


@router.get("/{project_id}")
def get_project(project_id: int) -> Project:
    entity = projects_repo[project_id]
    return Project(**entity)


@router.put("/{project_id}")
def update_project(project_id: int, project: Project) -> Project:
    entity = project.model_dump()
    projects_repo[project_id] = entity
    return entity


@router.delete("/{project_id}")
def delete_project(project_id: int):
    del projects_repo[project_id]
    return {"message": f"Project {project_id} deleted"}


projects_repo = {
    1: {"name": "generic-marketplace", "source": "https://github.com/Mikkkkkkkk/generic-marketplace", "link": None,
        "description": "A backend for a generic marketplace.", },
    2: {"name": "cat-accouts-api", "source": "https://github.com/Mikkkkkkk/cat-accouts-api", "link": None,
        "description": "An backend for a hypothetical cat social network.", }}
