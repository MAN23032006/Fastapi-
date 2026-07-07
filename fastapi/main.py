from fastapi import FastAPI,HTTPException

app = FastAPI()

students = [
    {"id": 1, "name": "Akhil", "course": "Python", "city": "Hyderabad"},
    {"id": 2, "name": "Sai", "course": "FastAPI", "city": "Vijayawada"},
    {"id": 3, "name": "Ravi", "course": "SQL", "city": "Guntur"},
    {"id": 4, "name": "Kiran", "course": "Python", "city": "Vizag"},
    {"id": 5, "name": "Meena", "course": "FastAPI", "city": "Chennai"}
]



@app.get('/students{student_id}')
def get_student_by_id(student_id:int):

    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(status_code = 404,detail = "student not found")




@app.get('/students/topper')
def get_topper():
    return{
        "name" : "chandefrbushan",
        "rank" : "topper"
    }

@app.get('/students')
def get_(course : str | None = None):
    if course is not None:
        filtered_students = []

        for student in students:
           if student["course"].lower() == course.lower():
            filtered_students.append(student)

        return filtered_students
    return students



products = [
    {
        "id": 1,
        "name": "Asus",
        "category": "Electronics",
        "price": 20000
    },
    {
        "id": 2,
        "name": "Samsung",
        "category": "Electronics",
        "price": 18000
    },
    {
        "id": 3,
        "name": "Apple",
        "category": "Electronics",
        "price": 75000
    },
    {
        "id": 4,
        "name": "Sony",
        "category": "Electronics",
        "price": 30000
    },
    {
        "id": 5,
        "name": "Dell",
        "category": "Electronics",
        "price": 45000
    },
    {
        "id": 6,
        "name": "HP",
        "category": "Electronics",
        "price": 40000
    },
    {
        "id": 7,
        "name": "Lenovo",
        "category": "Electronics",
        "price": 35000
    },
    {
        "id": 8,
        "name": "OnePlus",
        "category": "Electronics",
        "price": 28000
    },
    {
        "id": 9,
        "name": "Mi",
        "category": "Electronics",
        "price": 15000
    },
    {
        "id": 10,
        "name": "Realme",
        "category": "Electronics",
        "price": 12000
    }
]



@app.get('/products')
def get_products():
    return products

@app.get('/products')
def get_category(category : str | None = None):
    if category is not None:
         filtered_students = []
         for product in products:
            if product["category"].lower() == "category".lower():
                filtered_students.append(product)
            return   filtered_students
         

         
        
    return products     



