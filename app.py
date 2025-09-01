from flask import Flask, request, jsonify, send_from_directory
import requests
from flask_cors import CORS

app = Flask(__name__, static_url_path='', static_folder='static')
CORS(app)

MERCADO_LIVRE_API = "https://api.mercadolibre.com/sites/MLB/search?q={}"

@app.route('/api/search')
def search():
    query = request.args.get("q")
    if not query:
        return jsonify({"error": "Faltou o parâmetro q"}), 400

    try:
        url = MERCADO_LIVRE_API.format(query)
        response = requests.get(url)
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

if __name__ == '__main__':
    app.run(debug=True)
