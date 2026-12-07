from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "servicio": "api"
    }), 200


@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    documentos = [
        {
            "id": 1,
            "nombre": "Reglamento interno",
            "categoria": "Normativa"
        },
        {
            "id": 2,
            "nombre": "Manual de procedimientos",
            "categoria": "Procedimientos"
        },
        {
            "id": 3,
            "nombre": "Informe de gestión",
            "categoria": "Informes"
        }
    ]

    return jsonify(documentos), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)