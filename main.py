# from services import function_sumar

from typing import Union

from fastapi import FastAPI

app = FastAPI()


@app.get("/hola")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}

@app.get("/sumar_items/{a}/{b}")
def read_item(a: int, b: int):
    return a+ b

@app.get("/multiplicar/{a}/{b}")
def read_item(a: int, b: int):
    return {a * b}