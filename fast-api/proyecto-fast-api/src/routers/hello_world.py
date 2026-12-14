from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

router = APIRouter()

app = FastAPI(title =" Curso FastAPI + uv")

class Mensaje(BaseModel):
    texto: str
    prioridad: int = 1
    campo_interno: str


@app.get("/")
def read_root() -> dict[str,str]:
    return{
        "mensaje": "Hola desde FastAPI",
        "autor": "Eduardo Perez",
        "version": "0.13.7"
    }

@app.get("/Eduardo")
def endpoint_a() -> Mensaje:
    return Mensaje(texto="Hola", campo_interno="Judios desde Eduardo Perez")

@app.get("/Perez", response_model=Mensaje)
def endpoint_b():
    return {"texto": "Hola", "prioridad": 5, "campo_interno": "no debería salir"}

@app.get("/campo-extra", response_model=Mensaje)
def endpoint_b():
    return {"texto": "Hola", "prioridad": 5, "campo_interno": "no debería salir", "campo_extra":"no deberia salir"}