from sqlalchemy.orm import Session
import models, schemas

def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(name=student.name, age=student.age)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def update_student(db: Session, student: schemas.StudentUpdate):
    db_student = db.query(models.Student).filter(models.Student.id == student.id).first()
    if not db_student:
        return None
    
    db_student.name = student.name
    db_student.age = student.age

    db.commit()
    db.refresh(db_student)
    return db_student
    

def get_students(db: Session):
    db_student = models.Student()
    return db.query(models.Student).all()