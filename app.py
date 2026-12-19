
from flask import Flask, render_template, request, jsonify

from motor import diagnosticar
from conocimiento import base_conocimiento

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/api/diagnosticar", methods=["POST"])
def api_diagnosticar():

    respuestas = request.get_json(silent=True)

    if not isinstance(respuestas, dict):
        return jsonify({
            "error": "No se recibieron respuestas validas."
        }), 400

    preguntas = [
        "enciende",
        "imagen",
        "arranque",
        "lenta",
        "calienta",
        "reinicia",
        "internet",
        "sonido"
    ]

    for pregunta in preguntas:
        if pregunta not in respuestas or not isinstance(respuestas[pregunta], bool):
            return jsonify({
                "error": f"Falta una respuesta valida: {pregunta}"
            }), 400

    codigo = diagnosticar(respuestas)
    resultado = base_conocimiento.get(codigo)

    if resultado is None:
        return jsonify({
            "error": "No se encontro el resultado del diagnostico."
        }), 500

    return jsonify({
        "codigo": codigo,
        "falla": resultado["falla"],
        "solucion": resultado["solucion"]
    })


@app.route("/api/conocimiento")
def api_conocimiento():
    return jsonify(base_conocimiento)


if __name__ == "__main__":
    app.run(debug=True)
