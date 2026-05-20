from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    age: int

class StudentUpdate(BaseModel):
    id   : int
    name : str
    age  : int


class StudentResponse(StudentCreate):
    id: int

    class Config:
        orm_mode = True
