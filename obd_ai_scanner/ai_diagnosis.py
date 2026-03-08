import ollama


def analyze_obd_data(vehicle, codes, sensor_data=None):

    prompt = f"""
Eres un experto en diagnóstico automotriz.

Vehículo:
{vehicle}

Códigos OBD:
{codes}

Responde SIEMPRE en español.

Explica:

1. Qué significa el código
2. Causas probables
3. Nivel de gravedad
4. Qué revisar primero
5. Posibles soluciones
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]