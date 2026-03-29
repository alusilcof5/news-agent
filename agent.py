from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

from tools import buscar_noticias, filtrar_relevante

load_dotenv()

# 1. LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# 2. Prompt del sistema
SYSTEM_PROMPT = """Eres un investigador de noticias experto y objetivo.

Cuando recibas un tema o pregunta:
1. Evalúa si necesitas información actualizada (usa buscar_noticias)
2. Si el resultado es muy largo, usa filtrar_relevante para extraer lo clave
3. Si necesitas más contexto, busca de nuevo con términos distintos
4. Resume los hallazgos de forma clara, estructurada y neutral

Reglas importantes:
- Siempre indica la fuente o fecha aproximada de la información
- Si no encuentras información relevante, dilo claramente
- Para preguntas de conocimiento general (historia, matemáticas, etc.) responde directamente SIN usar herramientas
- Mantén las respuestas concisas: máximo 3-4 párrafos"""

# 3. Herramientas disponibles
herramientas = [buscar_noticias, filtrar_relevante]

# 4. Crear agente con langgraph (nueva API de langchain 1.x)
agente = create_react_agent(llm, herramientas, prompt=SYSTEM_PROMPT)


def ejecutor_invoke(input_text: str) -> dict:
    result = agente.invoke({"messages": [HumanMessage(content=input_text)]})
    output = result["messages"][-1].content
    return {"output": output}


# Uso básico
if __name__ == "__main__":
    respuesta = ejecutor_invoke("¿Qué ha pasado en IA esta semana?")
    print(respuesta["output"])