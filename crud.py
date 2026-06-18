from sqlalchemy.orm import Session
from models import Student


# CREATE
def create_student(db: Session, name: str, age: int, course: str):
    student = Student(name=name, age=age, course=course)

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


# GET ALL
def get_students(db: Session):
    return db.query(Student).all()


# GET BY ID
def get_student_by_id(db: Session, id: int):
    return db.query(Student).filter(Student.id == id).first()


# UPDATE
def update_student(db: Session, id: int, name: str, age: int, course: str):
    student = db.query(Student).filter(Student.id == id).first()

    if student:
        student.name = name
        student.age = age
        student.course = course
        db.commit()
        db.refresh(student)

    return student


# DELETE
def delete_student(db: Session, id: int):
    student = db.query(Student).filter(Student.id == id).first()

    if student:
        db.delete(student)
        db.commit()

    return student