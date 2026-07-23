from pydantic import BaseModel
from typing import List


class JobCreate(BaseModel):

    title: str

    company: str

    description: str

    required_skills: List[str]

    experience: str

    education: str


class JobResponse(BaseModel):

    id: int

    title: str

    company: str

    description: str

    required_skills: str

    experience: str

    education: str

    model_config = {
        "from_attributes": True
    }