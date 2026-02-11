#import google.generativeai as genai
from google import genai
from modulos.configuracion import GEMINI_MODEL, GEMINI_API_KEY, EMOJI_PENSANDO

def configurar_gemini():
    print("Configurando la API de Gemini...")
    print(GEMINI_API_KEY)
    if not GEMINI_API_KEY  or GEMINI_API_KEY == "":
        print("No se encuentra configurada la API de Gemini")
        return False
    # Configura el SDK con la API de Gemini
    #genai.configure(api_key=GEMINI_API_KEY)
    return True

def generar_flashcards(tema, cantidad=3):
    prompt = f"""Eres un tutor experto. Genera {cantidad} flashcards sobre: {tema}

    FORMATO (respeta exactamente):
    📇 FLASHCARD 1:
    Pregunta: [pregunta corta y clara]
    Respuesta: [respuesta concisa, máximo 2 oraciones]

    📇 FLASHCARD 2:
    Pregunta: [pregunta corta y clara]
    Respuesta: [respuesta concisa, máximo 2 oraciones]

    (continúa hasta {cantidad} flashcards)

    REGLAS:
    - Preguntas claras y directas
    - Respuestas de máximo 2 oraciones
    - Cubre los conceptos más importantes del tema
    - Ordena de lo más básico a lo más avanzado
    """
    # Debemos enviar el prompt a la función para que conecte con la IA
    return enviar_a_gemini(prompt)

def generar_quizz(tema, cantidad=5):
    """
        Genera un quiz de opción múltiple sobre un tema

        Args:
            tema (str): Tema sobre el cual generar el quiz
            cantidad (int): Número de preguntas (default: 5)

        Returns:
            tuple: (éxito, contenido)
        """
    prompt = f"""Eres un tutor experto. Genera un quiz de {cantidad} preguntas sobre: {tema}

        FORMATO (respeta exactamente):
        ❓ PREGUNTA 1:
        [Pregunta clara y específica]

        a) [opción incorrecta pero plausible]
        b) [opción correcta]
        c) [opción incorrecta pero plausible]
        d) [opción incorrecta pero plausible]

        ✅ Respuesta correcta: b
        💡 Explicación: [breve explicación de por qué esta es la respuesta correcta]

        ❓ PREGUNTA 2:
        [continúa el mismo formato]

        REGLAS:
        - Preguntas claras y sin ambigüedades
        - 4 opciones por pregunta (a, b, c, d)
        - Solo UNA respuesta correcta
        - Mezcla la posición de la respuesta correcta (no siempre en 'b')
        - Opciones incorrectas deben ser plausibles pero claramente diferentes
        - Incluye explicación breve para cada respuesta
        - Ordena de lo más básico a lo más avanzado
        - Cubre diferentes aspectos del tema
        """
    return enviar_a_gemini(prompt)


def generar_explicacion(concepto):
    """
    Genera una explicación simple y clara de un concepto con ejemplos

    Args:
        concepto (str): Concepto a explicar

    Returns:
        tuple: (éxito, contenido)
    """
    prompt = f"""Eres un tutor experto que explica conceptos de forma simple y clara. 
    Explica el siguiente concepto: {concepto}

    FORMATO (respeta exactamente):
    📖 EXPLICACIÓN: {concepto}

    🎯 DEFINICIÓN SIMPLE:
    [Explicación en 2-3 oraciones simples, como si le hablaras a alguien que nunca 
    ha escuchado del tema. Evita tecnicismos innecesarios]

    🔑 PUNTOS CLAVE:
    • [Punto importante 1 - una oración]
    • [Punto importante 2 - una oración]
    • [Punto importante 3 - una oración]
    • [Punto importante 4 - una oración, si aplica]

    💡 EJEMPLO PRÁCTICO:
    [Un ejemplo concreto y cotidiano que ayude a entender el concepto. 
    Debe ser algo con lo que la persona pueda relacionarse fácilmente]

    🌟 ANALOGÍA:
    [Compara el concepto con algo familiar del día a día para hacerlo más 
    comprensible. Ej: "Es como..." o "Imagina que..."]

    📚 PARA RECORDAR:
    [Una frase corta o truco mnemotécnico para memorizar el concepto fácilmente]

    REGLAS:
    - Usa lenguaje simple y claro
    - Evita jerga técnica a menos que sea esencial (y explícala si la usas)
    - Ejemplos deben ser del mundo real y cotidianos
    - La analogía debe ser fácil de visualizar
    - Máximo 3-4 puntos clave
    - Sé conciso pero completo
    """
    return enviar_a_gemini(prompt)

def enviar_a_gemini(prompt):
    try:
        print(f"{EMOJI_PENSANDO} IA generando respuesta...")

        client = genai.Client()

        respuesta = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )
        # Creando una instancia del modelo de Gemini
        # modelo = genai.GenerativeModel(GEMINI_MODEL)
        # Enviamos el prompt y obtenemos la respuesta
        # respuesta = modelo.generate_content(prompt)
        return True, respuesta.text
    except Exception as error:
        mensaje_error = str(error)
        if "API_KEY" in mensaje_error.upper():
            return False, "Error: API KEY inválida"
        elif "QUOTA" in mensaje_error.upper():
            return False, "Error: Ha excedido el límite de uso."
        else:
            return False, f"Error: {mensaje_error}"