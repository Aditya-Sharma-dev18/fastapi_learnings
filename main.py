from fastapi import FastAPI,Path,HTTPException,Query
from pydantic import BaseModel,Field,computed_field
import json
from fastapi.responses import JSONResponse
from typing import List,Annotated,Literal, Optional

from field_validator import Patient

class patient(BaseModel):
    id:Annotated[str,Field(...,description="The unique identifier for the patient",example="P001")]
    name:Annotated[str,Field(...,description="The name of the patient",example="John Doe")]
    city:Annotated[str,Field(...,description="The city where the patient lives",example="Anytown")]
    age:Annotated[int,Field(...,gt=0,lt=120,description="The age of the patient",example=30)]
    gender:Annotated[Literal["male","female"],Field(...,description="The gender of the patient",example="male")]
    height:Annotated[float,Field(...,description="The height of the patient in meters",example=1.75)]
    weight:Annotated[float,Field(...,description="The weight of the patient in kilograms",example=70.0)]

    @computed_field()
    @property
    def bmi(self) -> float:
        bmi=round(self.weight / (self.height ** 2), 2)
        return bmi
    @computed_field()
    @property
    def verdict(self)->str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"

 
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]


def load_data():
    with open("patient.json", "r") as file:
        data = json.load(file)
    return data

def save_data(data):
    with open("patient.json","w") as file:
        json.dump(data,file)

app=FastAPI()
@app.get("/")
def hello():
    return{"message":"patient management system is running"}
@app.get("/about")
def about():
    return{"message":"This is a patient management system API built with FastAPI."}

@app.get("/view")
def view_patients():
    data = load_data()
    return data



@app.get("/patient/{patient_id}")
def view_patient(patient_id:str=Path(...,description="The ID of the patient to retrieve",example="P001")):
    data=load_data()
    if patient_id in data:
        return data[patient_id]
    else:
        raise HTTPException(status_code=404, detail="Patient not found")
        




@app.get("/sort")
def sort_patients(
    sort_by: str = Query(...),
    order: str = Query("asc")
):
    data = load_data()

    if sort_by not in ["height", "weight", "bmi"]:
        raise HTTPException(status_code=400, detail="Invalid sort field")

    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order")

    reverse = True if order == "desc" else False

    sorted_data = dict(
        sorted(
            data.items(),
            key=lambda x: x[1][sort_by],
            reverse=reverse
        )
    )

    return sorted_data



@app.post("/create")
def create_patient(patient: patient):
    data=load_data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient with this ID already exists")
    data[patient.id]=patient.model_dump(exclude=['id'])

    save_data(data)

    return JSONResponse(status_code=201, content={"message": "Patient created successfully"})

@app.put("/update/{patient_id}")
def update_patient(patient_id :str , patient_update:PatientUpdate):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")
    existing_patient_info=data[patient_id] 
    updated_patient_info=patient_update.model_dump(exclude_unset=True)
    for key ,value in updated_patient_info.items():
        existing_patient_info[key]=value
    existing_patient_info['id' ]=patient_id
    patient_pydantic_obj=Patient(**existing_patient_info)
    patient_dict=patient_pydantic_obj.model_dump(exclude={'id'})
    data[patient_id]=existing_patient_info
    save_data(data)
    
   