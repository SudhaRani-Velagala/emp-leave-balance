from uuid import uuid4
from fastapi import FastAPI,status
from app.schema import EmployeeCreate
from app.logger import logger

app = FastAPI()
logger.info("Leave Management API started")
employees = []
@app.get("/")
def home():
    return {"message": "Leave Management API"}


@app.post("/employees", status_code=status.HTTP_201_CREATED)

def create_employee(employee: EmployeeCreate):
    logger.info(
    f"Creating employee: {employee.name}"
)
    employee_data = {
    "id" : str(uuid4()),
    "name" : employee.name,
    "email" : employee.email,
    "department" : employee.department
    }


    employees.append(employee_data)
    logger.info(
    f"Employee created successfully. "
    f"ID={employee_data['id']}, "
    f"Name={employee_data['name']}"
)
    return employee_data

