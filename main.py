from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de Alumnos")

# "Base de datos" en memoria
alumnos_db = {
    "juan": 8.5,
    "maria": 9.0,
    "pedro": 6.5
}

class NotaUpdate(BaseModel):
    nombre: str
    nota: float

@app.get("/")
def home():
    return {"mensaje": "API de Notas Online. Ve a /docs para probar."}

# 1. Consultar nota
@app.get("/nota/{nombre}")
def obtener_nota(nombre: str):
    nombre = nombre.lower()
    if nombre in alumnos_db:
        return {"alumno": nombre, "nota": alumnos_db[nombre]}
    raise HTTPException(status_code=404, detail="Alumno no encontrado")

# 2. Asignar o actualizar nota
@app.post("/nota")
def asignar_nota(datos: NotaUpdate):
    nombre = datos.nombre.lower()
    if datos.nota < 0 or datos.nota > 10:
        raise HTTPException(status_code=400, detail="La nota debe estar entre 0 y 10")
    
    alumnos_db[nombre] = datos.nota
    return {"mensaje": f"Nota de {nombre} actualizada a {datos.nota}"}