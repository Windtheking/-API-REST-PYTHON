"""
This will be a test for the ussage of a API call for a AI

"""
# from services import index_list
import string
from fastapi import FastAPI
import json

app = FastAPI()


@app.get("/list")
def get_list():
    nombres = [
        "santiago","jhan","sebastian","ricardo","adriana"
    ]

    resultado = {
        "nombres":nombres
    }
    return json.dumps(resultado)

@app.get("/list_add/{n}")
def add_list(n: str):
    nombres = [
        "santiago","jhan","sebastian","ricardo","adriana"
    ]
    nombres.append(n)
    return {
        "data": [{"nombre": nombre} for nombre in nombres]
    }

@app.get("/list_delete/{n}")
def delete_list(n: str):
    nombres = [
        "santiago","jhan","sebastian","ricardo","adriana"
    ]
    nombres.remove(n)
    return {
        "data": [{"nombre": nombre} for nombre in nombres]
    }