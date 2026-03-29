import logging
import time

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agent import ejecutor_invoke

# ----------------------
# Configurar logging
# ----------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

# ----------------------
# Crear app FastAPI
# ----------------------
app = FastAPI(
    title="Agente Investigador de Noticias",
    description="API REST para consultar al agente investigador basado en LangChain",
    version="1.0.0",
)

# ----------------------
# Configurar CORS
# ----------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------
# Modelos Pydantic
# ----------------------
class Pregunta(BaseModel):
    texto: str

    model_config = {
        "json_schema_extra": {
            "example": {"texto": "¿Qué ha pasado en IA esta semana?"}
        }
    }


class Respuesta(BaseModel):
    respuesta: str
    tiempo_ms: int

# ----------------------
# Endpoints
# ----------------------
@app.get("/")
async def root():
    return {"status": "ok", "mensaje": "Agente Investigador activo"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/agent", response_model=Respuesta)
async def consultar(pregunta: Pregunta):
    """Consulta al agente investigador de noticias."""
    if not pregunta.texto.strip():
        raise HTTPException(status_code=422, detail="La pregunta no puede estar vacía")

    if len(pregunta.texto) > 500:
        raise HTTPException(
            status_code=422, detail="La pregunta es demasiado larga (máx 500 chars)"
        )

    logger.info(f"Nueva consulta: {pregunta.texto[:100]}")
    inicio = time.time()

    try:
        resultado = ejecutor_invoke(pregunta.texto)
        tiempo_ms = int((time.time() - inicio) * 1000)
        logger.info(f"Consulta completada en {tiempo_ms}ms")
        return Respuesta(respuesta=resultado["output"], tiempo_ms=tiempo_ms)

    except Exception as e:
        logger.error(f"Error procesando consulta: {e}")
        raise HTTPException(status_code=500, detail=f"Error del agente: {str(e)}")

# ----------------------
# Ejecutar con uvicorn
# ----------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)