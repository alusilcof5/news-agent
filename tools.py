from langchain_core.tools import tool
from duckduckgo_search import DDGS


@tool
def buscar_noticias(consulta: str) -> str:
    """Busca noticias recientes sobre el tema dado.
    Usa esta herramienta cuando necesites información actualizada
    que no conoces o que puede haber cambiado recientemente.
    Devuelve titulares y resumen de los resultados más relevantes.
    NO la uses para preguntas de conocimiento general o matemáticas.

    Args:
        consulta: Término o frase de búsqueda en español o inglés.

    Returns:
        Cadena con los titulares y snippets de los resultados.
    """
    try:
        with DDGS() as ddg:
            resultados = list(ddg.text(consulta, max_results=5))
        if not resultados:
            return "No se encontraron resultados para la búsqueda."
        return str(resultados)[:1500]
    except Exception as e:
        return f"Error al buscar noticias: {str(e)}"


@tool
def filtrar_relevante(texto: str, tema: str) -> str:
    """Filtra y extrae la información más relevante de un texto largo.
    Úsala después de buscar_noticias si la respuesta es muy extensa
    y necesitas extraer solo lo relacionado con el tema específico.

    Args:
        texto: Texto largo a filtrar.
        tema: Tema o palabra clave sobre la que filtrar.

    Returns:
        Fragmentos relevantes del texto original.
    """
    lineas = texto.split("\n")
    relevantes = [l for l in lineas if tema.lower() in l.lower()]
    return "\n".join(relevantes)[:800] if relevantes else texto[:500]


# Prueba independiente
if __name__ == "__main__":
    print("=== Test buscar_noticias ===")
    resultado = buscar_noticias.invoke({"consulta": "inteligencia artificial noticias hoy"})
    print(resultado[:300])
