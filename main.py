
# products = [

#   {
#     "id": 101,
#     "name": "Wireless Mouse",
#     "price": 500,
#     "quantity": 10
#   },
#   {
#     "id": 102,
#     "name": "Mechanical Keyboard",
#     "price": 1800,
#     "quantity": 7
#   },
#   {
#     "id": 103,
#     "name": "USB-C Charger",
#     "price": 900,
#     "quantity": 15
#   },
#   {
#     "id": 104,
#     "name": "Bluetooth Speaker",
#     "price": 2200,
#     "quantity": 5
#   },
#   {
#     "id": 105,
#     "name": "Laptop Stand",
#     "price": 1200,
#     "quantity": 12
#   }
# ]

# class ProductUpdate(BaseModel):
#     name : str
#     price : int
#     quantitty : str

# @app.get('/products')
# def get_details():
#     return products


# @app.put('/products{product_id}')
# def update_product(product_id: int, product : ProductUpdate):
#     for existing_product in products:
#         if existing_product["id"] == product_id:
#             existing_product

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# In-memory data
movies = [
    {
        "id": 1,
        "title": "3 Idiots",
        "director": "Rajkumar Hirani",
        "genre": "Comedy Drama",
        "language": "Hindi",
        "release_year": 2009
    },
    {
        "id": 2,
        "title": "Baahubali",
        "director": "S S Rajamouli",
        "genre": "Action Drama",
        "language": "Telugu",
        "release_year": 2015
    }
]

# Pydantic model for updating a movie
class MovieUpdate(BaseModel):
    title: str
    director: str
    genre: str
    language: str
    release_year: int


@app.get("/")
def home():
    return {"message": "Welcome to Movies API"}


@app.get("/movies")
def get_movies():
    return movies


@app.get("/movies/{movie_id}")
def get_movie(movie_id: int):
    for movie in movies:
        if movie["id"] == movie_id:
            return movie
    raise HTTPException(status_code=404, detail="Movie not found")


@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, updated_movie: MovieUpdate):
    for movie in movies:
        if movie["id"] == movie_id:
            movie["title"] = updated_movie.title
            movie["director"] = updated_movie.director
            movie["genre"] = updated_movie.genre
            movie["language"] = updated_movie.language
            movie["release_year"] = updated_movie.release_year

            return {
                "message": "Movie updated successfully",
                "movie": movie
            }

    raise HTTPException(status_code=404, detail="Movie not found")