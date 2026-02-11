try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from modulos.asistente_ia import configurar_gemini, generar_quizz, generar_explicacion
from modulos.interfaz import mostrar_menu, pedir_opcion, pedir_tema, valida_entrada, es_cancelar, mostrar_resultado
from modulos.asistente_ia import generar_flashcards

def procesar_flashcards():
    tema = pedir_tema("Generar Flashcards.")
    if not valida_entrada(tema):
        print("Usted debe escribir un tema para interactuar con el asistente de IA.")
        return
    if es_cancelar(tema):
        print("Operación cancelada.")
        return
    exito, contenido = generar_flashcards(tema)
    mostrar_resultado(exito, contenido)


def procesar_quizz():
    tema = pedir_tema("Generar Mini Quiz.")
    if not valida_entrada(tema):
        print("Usted debe escribir un tema para interactuar con el asistente de IA.")
        return
    if es_cancelar(tema):
        print("Operación cancelada.")
        return

    # Preguntar cuántas preguntas desea
    try:
        cantidad_input = input("¿Cuántas preguntas deseas? (1-15, default: 5): ").strip()
        if cantidad_input == "":
            cantidad = 5
        else:
            cantidad = int(cantidad_input)
            if cantidad < 1 or cantidad > 15:
                print("Cantidad inválida. Se usarán 5 preguntas.")
                cantidad = 5
    except ValueError:
        print("Entrada inválida. Se usarán 5 preguntas.")
        cantidad = 5

    exito, contenido = generar_quizz(tema, cantidad)
    mostrar_resultado(exito, contenido)


def procesar_explicacion():
    concepto = pedir_tema("Explicar un Concepto.")
    if not valida_entrada(concepto):
        print("Usted debe escribir un concepto para interactuar con el asistente de IA.")
        return
    if es_cancelar(concepto):
        print("Operación cancelada.")
        return

    exito, contenido = generar_explicacion(concepto)
    mostrar_resultado(exito, contenido)


def bucle_principal():
    continuar = True
    while continuar:
        mostrar_menu()
        opcion = pedir_opcion()
        if opcion == "1":
            procesar_flashcards()
        elif opcion == "2":
            procesar_quizz()
        elif opcion == "3":
            procesar_explicacion()
        elif opcion == "0" or opcion.lower() == "salir":
            print("👋 ¡Hasta luego!")
            continuar = False

        else:
            print("❌ Opción no válida. Por favor elige 1, 2, 3 o 0 para salir.")
            input("Presiona Enter para continuar...")
def main():
    if not configurar_gemini():
        print("Revisa las configuracion de la API o el .env")
        return
    # Ejecuta el bucle principal
    bucle_principal()

if __name__ == "__main__":
    main()