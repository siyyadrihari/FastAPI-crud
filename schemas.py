from pydantic import BaseModel

# For CREATE & UPDATE
class StudentCreate(BaseModel):
    name: str
    age: int
    course: str


# For RESPONSE
class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    course: str

    class Config:
        from_attributes = True