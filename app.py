from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({
        "Nombre": "Erick Eduardo Garrido Vásquez",
        "Cancion Favorita": "Feel Good Inc. - Gorillaz",
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)