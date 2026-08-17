from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int 
    weight: float   #kg
    height: float   #meter
    married: bool  
    allergies: List[str]
    contact_details: Dict[str,str]

    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = round(self.weight / (self.height**2), 2)
        return bmi



def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print("BMI: ", patient.calculate_bmi)
    print('updated')

patient_info = {'name': 'John', 'email': 'abc@hdfc.com','age': 63, 'weight': 78.4, 'height': 1.72, 'married':True, 'allergies':['pollen', 'dust'], 'contact_details': {'phone': '12345'}}
patient1 = Patient(**patient_info)

update_patient_data(patient1)