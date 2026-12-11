from pydantic import BaseModel
class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str

class patient(BaseModel):
    name: str
    age: int
    address: Address

address_dict={"street": "123 Main St", "city": "Anytown", "state": "CA", "zip_code": "12345"}
address1 = Address(**address_dict)

patient_data={
    "name": "John Doe",
    "age": 30,
    "address":address1
}
patient_instance = patient(**patient_data)
print(patient_instance)