from pydantic import BaseModel, EmailStr, model_validator, computed_field

class Student(BaseModel):
    name: str
    roll: int
    major: str
    email: EmailStr

    @model_validator(mode='after')
    def check_email(cls, model):
        em = model.email.split('@')[0]
        if model.name  not in em:
            raise ValueError('Wrong Email')
        return model

    @computed_field
    @property
    def student_id(self) -> str:
        id = self.major[:3].upper() + str(self.roll)
        return id


def check_student(student: Student):
    print(student.name)
    print(student.roll)
    print(student.major)
    print(student.student_id)

student1 = {'name': 'Aman', 'roll': 231, 'major': 'Math', 'email': 'Aman123@gmail.com'}
check_student(Student(**student1))
