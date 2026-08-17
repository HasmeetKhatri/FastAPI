from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: int

class Patient(BaseModel):
    name: str
    gender: str = 'M'
    age: int
    address: Address

address_dict = {'city': 'aurangabad', 'state': 'bihar', 'pin': 824101}
address1 = Address(**address_dict)

patient_dict = {'name': 'John', 'age': 34, 'address': address1}
patient1 = Patient(**patient_dict)

temp = patient1.model_dump(include= ['name', 'gender'])    # or model_dump_json() for json format
temp1 = patient1.model_dump(exclude= {'address': ['state']})
temp2 = patient1.model_dump(exclude_unset= True)
print(temp1)
print(type(temp))