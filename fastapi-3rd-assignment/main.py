
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 1. Define the schema (what incoming data must look like)
class NoteCreate(BaseModel):
    title: str
    genre: str
    author: str
    language: str

# 2. Mock Database
notes = [
 {
 "id": 1,
 "title": "FastAPI Intro",
 "content": "FastAPI is used to build backend APIs in Python.",
 "category": "Backend",
 "priority": "High"
 },
 {
     "id": 2,
 "title": "Request Body",
 "content": "A request body carries data sent by the client.",
 "category": "API",
 "priority": "Medium"
 }
]
  

# Get Endpoint
@app.get('/notes')
def get_all_books():
    # Pro Tip: It's better to return the actual books list here!
    return notes


# Post Endpoint
@app.post('/notes', status_code=201)
def create_note(note: NoteCreate): # Fix 1: Fixed capitalization of Book
    
    # Fix 3: Loop through database using 'b', not 'book'
    new_id = max((note["id"] for note in  notes), default=0) + 1

    new_note = {
        "id": new_id, # Fix 4: Don't forget to save the generated ID!
        "title": NoteCreate.title,
        "author": NoteCreate.author,
        "genre": NoteCreate.genre,
        "language": NoteCreate.language 
    }

    notes.append(new_note)

    return {
        "message": "Note Added Successfully", # Fix 2: Added missing comma
        "Note": new_note
     }













