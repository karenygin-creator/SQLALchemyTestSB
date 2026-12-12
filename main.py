from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from base import Base
from database import engine, Session
from models import Student

Base.metadata.create_all(engine)
print("Таблицы успешно созданы")
session = Session()
try:
    students= session.scalars(
        select(Student)
    ).all()
    for student in students:
        print(student.name)
    # students = [
    #     Student(name="Aboba", age=34),
    #     Student(name="Vasya", age=20),
    #     Student(name="Bob", age=30),
    #     Student(name="Cathy", age=40),
    #     Student(name="David", age=50)
    # ]
    # session.add_all(students)
    # session.commit()
    # print("Студент добавлен")
    # for i in students:
    #     print(i.id,i.name, i.age)

except SQLAlchemyError as e:
    session.rollback()
    print("ERROR",e)
finally:
    session.close()