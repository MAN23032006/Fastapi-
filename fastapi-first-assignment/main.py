from fastapi import FastAPI

app = FastAPI()
@app.get('/')
def greet():
    return {
            "message": "Welcome to my first FastAPI assignment"
            }


@app.get('/about')
def about():
    return {
    "student_name": "Your Name",
    "course": "FastAPI",
    "topic": "First API Assignment",
    "status": "Learning"
    }

@app.get('/courses')
def courses():
        return [
                {
                "id": 1,
                "name": "Python Basics",
                "duration": "1 week"
                },
                {
                "id": 2,
                "name": "FastAPI",
                "duration": "2 weeks"
                },
                {
                "id": 3,
                "name": "SQL Basics",
                "duration": "1 week"
                }
                    ]


@app.get('/student')
def get_student():
     return{
          "name":"manik"
     
}

