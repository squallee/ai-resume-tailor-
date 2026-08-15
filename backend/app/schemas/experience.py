from pydantic import BaseModel


class ExperienceCreate(BaseModel):
    company: str
    title: str