from fastapi import FastAPI,Path,HTTPException,Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field
import json
from typing import Annotated,Literal,Optional


app = FastAPI()

class Patient(BaseModel):
    id : str
    name:str
    age:int
    gender:str
    email:str
    phone:int
    blood_group:str
    disease:str
    doctor:str
    apointment_data:str
    status:str

class UpdatedInfo(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None)]
    gender: Annotated[Optional[Literal["Male", "Female", "Other"]], Field(default=None)]
    email: Annotated[Optional[str], Field(default=None)]
    phone: Annotated[Optional[str], Field(default=None)]
    blood_group: Annotated[Optional[str], Field(default=None)]
    disease: Annotated[Optional[str], Field(default=None)]
    doctor: Annotated[Optional[str], Field(default=None)]
    appointment_date: Annotated[Optional[str], Field(default=None)]
    status: Annotated[Optional[str], Field(default=None)]

def save_data(data):
    with open("patient.json","w") as f:
        json.dump(data,f)


def load_data():
    
    with open ("patient.json","r") as f:
        data = json.load(f)

    return data
# home route
@app.get("/")
def root():
    return {"message":"All OK!"}

# View data
@app.get("/view")
def view_data():
    data   = load_data()
    return data


# view specific data
@app.get("/patient/{patient_id}") # path -> Increase the code redibilty
def view_patient(patient_id:str = Path(...,description='Give the patient id ',examples='101')):

    data = load_data()

    if patient_id in data:
        return data[patient_id]
    else:
        raise HTTPException(status_code=404,detail='Patient data not found')



# sort data
@app.get("/sort") # input
def sort(sort_by: str = Query(..., description="Sort by age")):

    if sort_by not in ["age"]: # CHECK
        raise HTTPException(
            status_code=400,
            detail="Wrong value selected"
        )

    data = load_data() # LOAD

   
    sorted_data = sorted( # SORT
        data.values(),
        key=lambda x: x.get(sort_by),
        reverse=True
    )

    return sorted_data # RETURN 


# Create data
@app.post("/create")
def create_data(patient:Patient):

    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code=400,detail="Petient id already exist")
    # pydantic object -> dict
    data[patient.id] = patient.model_dump(exclude=["id"])
    # key              values
    save_data(data)

    return JSONResponse(status_code=200,content={"message":"Patient data added"})

# DELETE

@app.delete("/delete/{patient_id}")

def delete_patient(patient_id:str):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail="Patient id doest not exit")

    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=200,content=("Patient data deleted!"))

#UPDATE

@app.put("/edit/{pateint_id}")
def update(pateint_id:str,updated_data:UpdatedInfo):

    data = load_data()

    if pateint_id not in data:
        raise HTTPException(status_code=404,detail="PatientId doest not exit")

    exiting_data = data[pateint_id]

    updata_info = updated_data.model_dump(exclude_unset=True)

    for key,value in updata_info.items():
        exiting_data[key] = value

    exiting_data["id"] = pateint_id

    data[pateint_id] = exiting_data

    save_data(data)

    return JSONResponse(status_code=200,content={"message":"Data patient updated successfully"})    



