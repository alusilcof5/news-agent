"""
Pruebas del Agente Investigador de Noticias.
Ejecutar con: python test_agente.py
"""

from agent import ejecutor

preguntas_prueba = [
    # DEBE usar herramienta buscar_noticias
    "¿Qué ha pasado en inteligencia artificial esta semana?",
    "Últimas noticias sobre Tesla",
    "Noticias de economía en América Latina hoy",
    # NO debe usar herramienta (conocimiento general)
    "¿Quién fue el primer presidente de España?",
    "¿Cuánto es 2 + 2?",
]

print("=" * 60)
print("TEST DEL AGENTE INVESTIGADOR DE NOTICIAS")
print("=" * 60)

resultados = []
for i, q in enumerate(preguntas_prueba, 1):
    print(f"\n[{i}/{len(preguntas_prueba)}] PREGUNTA: {q}")
    print("-" * 40)
    try:
        r = ejecutor.invoke({"input": q})
        output = r["output"]
        resultados.append({"pregunta": q, "respuesta": output, "ok": True})
        print(f"RESPUESTA (primeros 200 chars):\n{output[:200]}...")
    except Exception as e:
        resultados.append({"pregunta": q, "error": str(e), "ok": False})
        print(f"ERROR: {e}")

print("\n" + "=" * 60)
exitosos = sum(1 for r in resultados if r["ok"])
print(f"Tests completados: {exitosos}/{len(resultados)}")
if exitosos < len(resultados):
    print("\nTests fallidos:")
    for r in resultados:
        if not r["ok"]:
            print(f"  - {r['pregunta']}: {r.get('error')}")
