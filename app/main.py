
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Employee Management System")


# Define employee data structure
class Employee(BaseModel):
    employee_id: int
    name: str
    email: str
    department: str
    salary: float


# In-memory employee storage
employees: list[Employee] = []


# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Employee Management System"}


# Health endpoint
@app.get("/health")
def health_check():
    return {"status": "Application is running"}


# Create employee
@app.post("/employees")
def create_employee(employee: Employee):
    for existing_employee in employees:
        if existing_employee.employee_id == employee.employee_id:
            raise HTTPException(
                status_code=409,
                detail="Employee ID already exists"
            )

    employees.append(employee)

    return {
        "message": "Employee created successfully",
        "employee_details": employee
    }


# Get all employees
@app.get("/employees")
def get_all_employees():
    return employees


# Get employee by ID
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for employee in employees:
        if employee.employee_id == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


# Update employee
@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, updated_employee: Employee):
    for index, employee in enumerate(employees):
        if employee.employee_id == employee_id:

            if updated_employee.employee_id != employee_id:
                raise HTTPException(
                    status_code=400,
                    detail="Employee ID in URL and request body must match"
                )

            employees[index] = updated_employee

            return {
                "message": "Employee updated successfully",
                "employee_details": updated_employee
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


# Delete employee
@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    for index, employee in enumerate(employees):
        if employee.employee_id == employee_id:
            deleted_employee = employees.pop(index)

            return {
                "message": "Employee deleted successfully",
                "employee_details": deleted_employee
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
