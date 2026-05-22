from fastapi import FastAPI,Path
from typing import Optional
from pydantic import BaseModel

app= FastAPI()


student= {
    1: {
        "name": "john",
        "age" : 17,
        "year" :" 12"
    }
}

class student(BaseModel):
    name:str
    age: int
    year: str


@ app.get("/")
def index():
    return{"name":"fast data"}

@ app.get("/ get-student/{student_id}")
def get_student( student_id : int=(None,description="the id of the student you want to view")):
    return students[student_id]

@ app.get("/get-by-name")
def get_student(*,student_id :int, name: Optional[str] == None , test:int):
  for student_id in student:
       if students [student_id]["name"]== name:
           return student[student_id]
  return {"Data":"Not found"}