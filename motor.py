
from conocimiento import base_conocimiento


def diagnosticar(respuestas):

    if not respuestas["enciende"]:
        return "no_enciende"

    if not respuestas["imagen"]:
        return "sin_imagen"

    if not respuestas["arranque"]:
        return "sin_arranque"

    if respuestas["lenta"]:
        return "lenta"

    if respuestas["calienta"]:
        return "sobrecalentamiento"

    if respuestas["reinicia"]:
        return "reinicios"

    if not respuestas["internet"]:
        return "internet"

    if not respuestas["sonido"]:
        return "sin_sonido"

    return "sin_diagnostico"


def obtener_resultado(codigo):
    return base_conocimiento[codigo]
