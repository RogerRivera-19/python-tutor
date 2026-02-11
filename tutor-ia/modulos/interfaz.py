from modulos.configuracion import MENSAJE_BIENVENIDA, MENSAJE_DESPEDIDA, MENSAJE_AYUDA, SEPARADOR, EMOJI_CORRECTO, EMOJI_INCORRECTO

def mostrar_menu():
    print(MENSAJE_BIENVENIDA)

def mostrar_despedida():
    print(MENSAJE_DESPEDIDA)

def mostrar_ayuda():
    print(MENSAJE_AYUDA)

def mostrar_resultado(exito, contenido):
    print(SEPARADOR)
    if exito:
        print(f'{EMOJI_CORRECTO} {contenido}')
    else:
        print(f'{EMOJI_INCORRECTO} {contenido}')

    print(SEPARADOR)
    input('Presione enter para continuar...')

def pedir_tema(texto_menu):
    print(f" Lo que desea hacer: {texto_menu}")
    tema = input("Dime el tema:")
    # Elimina espacios en blanco al inicio y al final
    return tema.strip()

def pedir_opcion():
    opcion = input("Dime la opción elegida:")
    return opcion.strip()

def pausar():
    input("Presiona Enter para continuar...")

def valida_entrada(texto):
    # Elimina espacios en blanco al inicio y al final y verifica si hay texto
    return texto.strip() != ""

def es_cancelar(texto):
    # Elimina espacios en blanco y devuelve si el usuario escribió cancelar
    return texto.strip().lower() == "cancelar"

