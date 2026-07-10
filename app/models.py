from pydantic import BaseModel


class Wiki(BaseModel):
    id: int
    name: str
    done: bool = False
    archived: str | None = None
