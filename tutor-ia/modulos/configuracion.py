import os

GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

# Modelo de lenguaje de Gemini
GEMINI_MODEL = 'gemini-3-flash-preview'

# Mensaje que se muestra al iniciar el programa
MENSAJE_BIENVENIDA = """
╔═══════════════════════════════════════════════════════════╗
║           📚 MI TUTOR DE ESTUDIO CON IA 🤖                 ║
╠═══════════════════════════════════════════════════════════╣
║                                                           ║
║   ¡Hola! Soy tu asistente de estudio personal.            ║
║   Puedo ayudarte a aprender cualquier tema.               ║
║                                                           ║
║   ¿Qué deseas hacer?                                      ║
║                                                           ║
║   1️⃣  Generar flashcards (tarjetas de memoria)            ║
║   2️⃣  Hacerme un mini quiz (preguntas de prueba)          ║
║   3️⃣  Explicarme un concepto de forma simple              ║
║   0️⃣  Salir del programa                                  ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
"""

# Mensaje que se muestra al salir del programa
MENSAJE_DESPEDIDA = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   ¡Éxito en tus estudios! 📖✨                             ║
║   Recuerda: la práctica constante es la clave.            ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
"""

# Mensaje de ayuda con instrucciones detalladas
MENSAJE_AYUDA = """
╔═══════════════════════════════════════════════════════════╗
║                    📖 AYUDA                                ║
╠═══════════════════════════════════════════════════════════╣
║                                                           ║
║   FLASHCARDS: Genera tarjetas con pregunta y respuesta    ║
║   para memorizar conceptos clave de cualquier tema.       ║
║                                                           ║
║   QUIZ: Crea preguntas de opción múltiple para evaluar    ║
║   tu comprensión del tema.                                ║
║                                                           ║
║   EXPLICACIÓN: Te da una explicación simple con puntos    ║
║   clave y ejemplos prácticos.                             ║
║                                                           ║
║   TIPS:                                                   ║
║   • Sé específico con los temas (ej: "fotosíntesis"       ║
║     en vez de solo "biología")                            ║
║   • Puedes estudiar cualquier materia                     ║
║   • Las respuestas son generadas por IA, verifica         ║
║     la información importante                             ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
"""

# Emojis para mostrar diferentes estados y mensajes
# Los emojis hacen la interfaz más amigable y visual
EMOJI_PENSANDO = "⏳"
EMOJI_CORRECTO = "✅"
EMOJI_INCORRECTO = "❌"
EMOJI_FLASHCARD = "📇"
EMOJI_QUIZ = "❓"
EMOJI_EXPLICACION = "📖"

# Permite separar la presentación para una mejor visualización
SEPARADOR= "=" * 50