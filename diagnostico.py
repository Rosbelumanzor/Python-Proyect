
# ============================================================
# SISTEMA EXPERTO DE DIAGNOSTICO DE COMPUTADORAS
# Lenguaje: Python
# Autor: [Escribe tu nombre]
# ============================================================

# ------------------------------------------------------------
# 1. BASE DE CONOCIMIENTO
# ------------------------------------------------------------
# Contiene las preguntas, reglas de diagnostico y soluciones.
# Cada regla representa una posible falla de computadora.

base_conocimiento = {
    "no_enciende": {
        "falla": "Problema de alimentacion electrica",
        "solucion": (
            "Verificar que el cable de corriente este conectado, "
            "probar otro tomacorriente y revisar la fuente de poder."
        )
    },

    "sin_imagen": {
        "falla": "Problema de video",
        "solucion": (
            "Verificar el cable HDMI o DisplayPort, comprobar "
            "el monitor y revisar la tarjeta grafica."
        )
    },

    "sin_arranque": {
        "falla": "Problema de arranque del sistema",
        "solucion": (
            "Revisar el disco de almacenamiento, verificar el orden "
            "de arranque en BIOS y reparar el sistema operativo."
        )
    },

    "lenta": {
        "falla": "Rendimiento bajo del sistema",
        "solucion": (
            "Cerrar programas innecesarios, liberar espacio, "
            "revisar el uso de memoria RAM y analizar el equipo "
            "en busca de malware."
        )
    },

    "sobrecalentamiento": {
        "falla": "Temperatura excesiva del equipo",
        "solucion": (
            "Limpiar los ventiladores, revisar el flujo de aire "
            "y comprobar el sistema de refrigeracion."
        )
    },

    "reinicios": {
        "falla": "Inestabilidad del sistema",
        "solucion": (
            "Revisar la memoria RAM, la fuente de poder, "
            "las temperaturas y los controladores."
        )
    },

    "internet": {
        "falla": "Problema de conexion a Internet",
        "solucion": (
            "Reiniciar el router, verificar el cable de red, "
            "comprobar el adaptador de red y revisar la configuracion IP."
        )
    },

    "sin_sonido": {
        "falla": "Problema de audio",
        "solucion": (
            "Verificar el volumen, seleccionar el dispositivo "
            "de salida correcto y revisar los controladores de audio."
        )
    },

    "sin_diagnostico": {
        "falla": "No se identifico una falla especifica",
        "solucion": (
            "Realizar una revision tecnica completa del equipo."
        )
    }
}


# ------------------------------------------------------------
# 2. MOTOR DE INFERENCIA
# ------------------------------------------------------------
# Realiza preguntas al usuario y utiliza sus respuestas
# para recorrer las reglas de diagnostico.


def preguntar(pregunta):
    """Solicita una respuesta valida de Si o No."""

    while True:
        respuesta = input(pregunta + " (si/no): ").strip().lower()

        if respuesta in ("si", "sí", "s", "1"):
            return True

        elif respuesta in ("no", "n", "0"):
            return False

        else:
            print("Respuesta no valida. Escriba Si o No.")


def diagnosticar():
    """Analiza los sintomas y determina la posible falla."""

    print("\n======================================")
    print("       DIAGNOSTICO DE COMPUTADORA")
    print("======================================")

    # Regla 1: La computadora no enciende
    if not preguntar("¿La computadora enciende?"):

        if preguntar("¿El cable de corriente esta conectado?"):
            if preguntar("¿El tomacorriente funciona correctamente?"):
                return "no_enciende"
            else:
                return "no_enciende"
        else:
            return "no_enciende"

    # Regla 2: Enciende, pero no muestra imagen
    if not preguntar("¿La computadora muestra imagen?"):
        return "sin_imagen"

    # Regla 3: Problema de arranque
    if not preguntar("¿El sistema operativo inicia correctamente?"):
        return "sin_arranque"

    # Regla 4: Rendimiento lento
    if preguntar("¿La computadora funciona demasiado lenta?"):
        return "lenta"

    # Regla 5: Sobrecalentamiento
    if preguntar("¿La computadora se calienta demasiado?"):
        return "sobrecalentamiento"

    # Regla 6: Reinicios inesperados
    if preguntar("¿La computadora se reinicia sola?"):
        return "reinicios"

    # Regla 7: Problemas de Internet
    if not preguntar("¿La computadora tiene conexion a Internet?"):
        return "internet"

    # Regla 8: Problemas de audio
    if not preguntar("¿La computadora reproduce sonido?"):
        return "sin_sonido"

    # Si no se detecta ninguna falla
    return "sin_diagnostico"


# ------------------------------------------------------------
# 3. PRESENTACION DEL RESULTADO
# ------------------------------------------------------------

def mostrar_resultado(codigo):
    """Muestra el diagnostico y la recomendacion tecnica."""

    resultado = base_conocimiento[codigo]

    print("\n======================================")
    print("          RESULTADO FINAL")
    print("======================================")

    print("Falla detectada:")
    print(resultado["falla"])

    print("\nRecomendacion tecnica:")
    print(resultado["solucion"])

    print("======================================")


# ------------------------------------------------------------
# 4. PROGRAMA PRINCIPAL
# ------------------------------------------------------------

def menu_principal():
    """Controla el menu y permite realizar varios diagnosticos."""

    while True:
        print("\n======================================")
        print(" SISTEMA EXPERTO DE COMPUTADORAS")
        print("======================================")
        print("1. Realizar diagnostico")
        print("2. Mostrar base de conocimiento")
        print("3. Salir")

        opcion = input("\nSeleccione una opcion: ").strip()

        if opcion == "1":
            codigo = diagnosticar()
            mostrar_resultado(codigo)

        elif opcion == "2":
            print("\n--- BASE DE CONOCIMIENTO ---")

            for codigo, datos in base_conocimiento.items():
                print("\nFalla:", datos["falla"])
                print("Solucion:", datos["solucion"])

        elif opcion == "3":
            print("\nGracias por utilizar el sistema experto.")
            break

        else:
            print("\nOpcion incorrecta. Intente nuevamente.")


# Ejecutar el programa
if __name__ == "__main__":
    menu_principal()
