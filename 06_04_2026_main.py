from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Employee(BaseModel):
    id:int
    name:str
    age:int

employees = [{"id":1,"name":"John Doe","age":30},{"id":2,"name":"Jane Doe","age":25}]


@app.get("/")
def read_root():
    print("First Employee : ", employees[0]["id"])
    return { employees[0]["id"]}


@app.get("/employees")
def get_employees():
    return employees

@app.get("/employee/{id}")
def get_employee(id:int):
    for employee in employees:
        if employee["id"] == id:
            return employee
    return {"error":"Employee not found"}

@app.post("/employee")
def create_employee(employee:Employee):
    employees.append(employee.dict())
    return employees

@app.put("/employee/{id}")
def update_employee(id:int, employee:Employee):
    for i, emp in enumerate(employees):
        if emp["id"] == id:
            employees[i] = employee.dict()
            return employees[i]
    return {"error":"Employee not found"}

@app.delete("/employee/{id}")
def delete_employee(id:int):
    for i, emp in enumerate(employees):
        if emp["id"] == id:
            del employees[i]
            return {"message":"Employee deleted"}
    return {"error":"Employee not found"}   