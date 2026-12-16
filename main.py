from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json


class Patient(BaseModel):
    id: Annotated[str, Field(..., description="The unique identifier for the patient", examples=["P001"])]
    name: Annotated[str, Field(..., description="The name of the patient", examples=["John Doe"])]
    city: Annotated[str, Field(..., description="The city where the patient lives", examples=["Anytown"])]
    age: Annotated[int, Field(..., gt=0, lt=120, description="The age of the patient", examples=[30])]
    gender: Annotated[Literal["male", "female"], Field(..., description="The gender of the patient", examples=["male"])]
    height: Annotated[float, Field(..., gt=0, description="The height of the patient in meters", examples=[1.75])]
    weight: Annotated[float, Field(..., gt=0, description="The weight of the patient in kilograms", examples=[70.0])]

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 25.0:
            return "Normal weight"
        elif self.bmi < 30.0:
            return "Overweight"
        return "Obesity"


class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0, lt=120)]
    gender: Annotated[Optional[Literal["male", "female"]], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]


def load_data() -> dict:
    with open("patient.json", "r") as file:
        return json.load(file)


def save_data(data: dict) -> None:
    with open("patient.json", "w") as file:
        json.dump(data, file, indent=4)


app = FastAPI()


@app.get("/")
def hello():
    return {"message": "Patient management system is running"}


@app.get("/about")
def about():
    return {"message": "This is a patient management system API built with FastAPI."}


@app.get("/view")
def view_patients():
    return load_data()


@app.get("/patient/{patient_id}")
def view_patient(
    patient_id: str = Path(..., description="The ID of the patient to retrieve", examples=["P001"])
):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")


@app.get("/sort")
def sort_patients(
    sort_by: str = Query(..., description="Sort by height, weight, or bmi"),
    order: str = Query("asc", description="Sort order: asc or desc"),
):
    data = load_data()

    if sort_by not in ["height", "weight", "bmi"]:
        raise HTTPException(status_code=400, detail="Invalid sort field")

    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order")

    reverse = order == "desc"

    sorted_data = dict(
        sorted(
            data.items(),
            key=lambda x: x[1][sort_by],
            reverse=reverse,
        )
    )
    return sorted_data


@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient with this ID already exists")

    data[patient.id] = patient.model_dump(exclude={"id"})
    save_data(data)

    return JSONResponse(status_code=201, content={"message": "Patient created successfully"})


@app.put("/update/{patient_id}")
def update_patient(patient_id: str, patient_update: PatientUpdate):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")

    existing_patient_info = data[patient_id]
    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value

    # Re-validate through Patient to recalculate computed fields (bmi and verdict)
    existing_patient_info["id"] = patient_id
    patient_pydantic_obj = Patient(**existing_patient_info) #
    data[patient_id] = patient_pydantic_obj.model_dump(exclude={"id"})

    save_data(data)
    return JSONResponse(status_code=200, content={"message": "Patient updated successfully"})


@app.delete("/delete/{patient_id}")
def delete_patient(patient_id:str):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200, content={"message": "Patient deleted successfully"})