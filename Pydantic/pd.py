from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give name of patient in less than 50 chars', examples=['Daniel', 'Sophie'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=False, description='Is the patient married')]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print('updated')

patient_info = {'name': 'John', 'email': 'abc@gmail.com', 'linkedin_url': 'https://linkedin.com', 'age': 30, 'weight':67.8, 'married':True, 'contact_details':{'phone':'12345'}}
patient1 = Patient(**patient_info)

update_patient_data(patient1)