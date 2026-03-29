# Agente de Noticias

API REST construida con **LangChain + OpenAI + DuckDuckGo + FastAPI** que actúa como un investigador de noticias autónomo. El agente decide cuándo buscar en la web y cuándo responder desde su conocimiento interno.

---

## 🗂 Estructura del proyecto

```
agente-noticias/
├── .env.example       ← Plantilla de variables de entorno
├── .gitignore
├── requirements.txt
├── tools.py           ← Herramientas del agente (búsqueda + filtrado)
├── agent.py           ← Configuración del agente LangChain
├── main.py            ← API FastAPI
├── test_agente.py     ← Suite de pruebas
└── README.md
```

---

## ⚙️ Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/tu-usuario/agent-news.git
cd agente-noticias

# 2. Crear entorno virtual
python -m venv .venv
source .venv/bin/activate      # Linux / macOS
.venv\Scripts\activate         # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar variables de entorno
cp .env.example .env
# Edita .env y añade tu OPENAI_API_KEY
```

---

## Uso

### Iniciar la API

```bash
uvicorn main:app --reload --port 8000
```

Accede a la documentación interactiva en: [http://localhost:8000/docs](http://localhost:8000/docs)

### Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Estado del servicio |
| GET | `/health` | Health check |
| POST | `/agent` | Consultar al agente |

### Ejemplo con curl

```bash
curl -X POST http://localhost:8000/agent \
     -H "Content-Type: application/json" \
     -d '{"texto": "¿Qué ha pasado en IA esta semana?"}'
```

### Respuesta esperada

```json
{
  "respuesta": "Esta semana en inteligencia artificial...",
  "tiempo_ms": 3240
}
```

---

## Pruebas

```bash
python test_agente.py
```

El agente se evalúa con 5 preguntas: 3 que **deben** activar la búsqueda web y 2 de conocimiento general que **no** deben usar herramientas.

---

## 🛠 Herramientas del agente

| Herramienta | Cuándo se usa |
|-------------|---------------|
| `buscar_noticias` | Información reciente o en tiempo real |
| `filtrar_relevante` | Cuando el resultado de búsqueda es muy extenso |

---

##  Variables de entorno

| Variable | Descripción |
|----------|-------------|
| `OPENAI_API_KEY` | Clave de la API de OpenAI (obligatoria) |

---

##  Dependencias principales

- [LangChain](https://python.langchain.com/) — Framework de agentes
- [OpenAI GPT-4o-mini](https://platform.openai.com/) — Modelo de lenguaje
- [DuckDuckGo Search](https://pypi.org/project/duckduckgo-search/) — Búsqueda sin API key
- [FastAPI](https://fastapi.tiangolo.com/) — Framework web
- [Uvicorn](https://www.uvicorn.org/) — Servidor ASGI

---


# news-agent
