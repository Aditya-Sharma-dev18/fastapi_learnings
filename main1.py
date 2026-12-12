from fastapi import FastAPI
from pydantic import BaseModel,Field,computed_field
import json
from typing import List,Annotated,Literal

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

 