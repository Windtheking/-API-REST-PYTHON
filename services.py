import json

def sumar(a,b):
    a + b


def index_list():
    nombres = [
        "santiago","jhan","sebastian","ricardo","adriana"
    ]

    resultado = {
        "nombres":nombres
    }
    return json.dumps(resultado)