from pydantic import BaseModel
from datetime import datetime


class ProjectMemberBase(BaseModel):
    role: str = "member"


class ProjectMemberCreate(ProjectMemberBase):
    user_id: str


class ProjectMemberResponse(ProjectMemberBase):
    id: str
    project_id: str
    user_id: str
    joined_at: datetime
    
    class Config:
        from_attributes = True
