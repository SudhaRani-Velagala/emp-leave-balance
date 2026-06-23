from uuid import uuid4
from fastapi import FastAPI,status
from app.schema import EmployeeCreate

app = FastAPI()

employees = []
@app.get("/")
def home():
    return {"message": "Leave Management API"}

print("STATUS CODE CONFIGURED:", status.HTTP_201_CREATED)
@app.post("/employees", status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate):

    employee_data = {
    "id" : str(uuid4()),
    "name" : employee.name,
    "email" : employee.email,
    "department" : employee.department
    }


    employees.append(employee_data)
    return employee_data