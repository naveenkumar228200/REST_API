from fastapi import FastAPI
app = FastAPI()

students = [
    {"id":1,"name":"Naveen","age":24,"departments":"CSE"},
    {"id":2,"name":"Anshika","age":23,"departments":"AI"},
    {"id":3,"name":"chota_don","age":23,"departments":"CSE"},
    {"id":4,"name":"Suchita","age":24,"departments":"AI"},
    {"id":5,"name":"Tushar","age":25,"departments":"CSE"},
    {"id":6,"name":"Ragini","age":24,"departments":"SWE"},
    {"id":7,"name":"Naxali","age":24,"departments":"CSE"},
    {"id":8,"name":"LUCKY","age":30,"departments":"SWE"}
]

@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_students(student_id:int):
    for st in students:
        if(st["id"]==student_id):
            return st
    return {"message":"student not found"}

@app.get("/")
def home():
    return {"message": "welcome to home"}

@app.post("/students")
def add_student(student:dict):
    students.append(student)
    return {
        "message":"student added succesfully",
        "student":student
    }

@app.put("/students/{student_id}")
def update_students(student_id:int,updated_student:dict):
    for i,st in enumerate(students):
        if(st["id"]==student_id):
            students[i] = {
                "id":student_id,
                **updated_student
            }
            return {
                "message":"Student updated succesfully",
                "student":students[i]
            }
    return {"message":"student not found"}



@app.patch("/students/{student_id}")
def patch_student(student_id:int,updated_data:dict):
    for i in students:
        if i["id"] == student_id:
            i.update(updated_data)

            return {
                "message": "student partially updated successfully",
                "student":i
            }
    return {
        "message":"studnet is not found"
    }

@app.delete("/students/{student_id}")
def delete_students(student_id:int):
    for i in students:
        if(i["id"]==student_id):
            students.remove(i)

            return{
                "message":"studnent deleted successfully"
            }
    return {"message":"student not found"}
