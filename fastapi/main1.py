# from fastapi import FastAPI

# app = FastAPI()


# students = [
#     {"id": 1, "name": "Akhil", "course": "Python", "city": "Hyderabad"},
#     {"id": 2, "name": "Sai", "course": "FastAPI", "city": "Vijayawada"},
#     {"id": 3, "name": "Ravi", "course": "SQL", "city": "Guntur"},
#     {"id": 4, "name": "Kiran", "course": "Python", "city": "Vizag"},
#     {"id": 5, "name": "Meena", "course": "FastAPI", "city": "Chennai"},
#     {"id": 6, "name": "Hemanth", "course": "Python", "city": "Hyderabad"}
# ]

# @app.get('/studetns')
# def get_stduents(course : str | None = None , city : str | None = None):
#     filtered_students = students
#     if course is not None:
#         filtered_students = [
#             student for student in students if student["course"].lower() == course.lower()
#         ]
  
#     if city is not None:
#         filtered_stidents = [
#             student for student in students if student["city"].lower() == city.lower()
#         ]
#     return filtered_students
        

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 1. Define the schema (what incoming data must look like)
class Book(BaseModel):
    title: str
    genre: str
    author: str
    language: str

# 2. Mock Database
books = [
    {
        "id": 1,
        "title": "The Guide",
        "author": "R K Narayan",
        "genre": "Fiction",
        "language": "English"
    },
    {
        "id": 2,
        "title": "Wings of Fire",
        "author": "A P J Abdul Kalam",
        "genre": "Biography",
        "language": "English"
    }
]

# Get Endpoint
@app.get('/books')
def get_all_books():
    # Pro Tip: It's better to return the actual books list here!
    return books


# Post Endpoint
@app.post('/books', status_code=201)
def create_book(book: Book): # Fix 1: Fixed capitalization of Book
    
    # Fix 3: Loop through database using 'b', not 'book'
    new_id = max((b["id"] for b in books), default=0) + 1

    new_book = {
        "id": new_id, # Fix 4: Don't forget to save the generated ID!
        "title": book.title,
        "author": book.author,
        "genre": book.genre,
        "language": book.language 
    }

    books.append(new_book)

    return {
        "message": "Book Added Successfully", # Fix 2: Added missing comma
        "book": new_book
    }








