from pydantic import BaseModel

class PostCreate(BaseModel):
    title: str
    content: str


class PostRespose(BaseModel):
    title: str
    content: str

