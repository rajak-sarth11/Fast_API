from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
import curd
from database import engine, SessionLocal
import schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/students/")
def create(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return curd.create_student(db, student)

@app.get("/students/")
def read(db: Session = Depends(get_db)):
    return curd.get_students(db)

@app.put("/student")
def update(student: schemas.StudentUpdate,db: Session = Depends(get_db)):
    return curd.update_student(db,student)

@app.get("/add")
def add_numbers(num1: int, num2: int):
    return {"addition": num1 + num2}


