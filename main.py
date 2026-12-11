from fastapi import FastAPI,Path,HTTPException,Query
import json
from pydantic import BaseModel, Field
def load_data():
    with open("patient.json", "r") as file:
        data = json.load(file)
    return data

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