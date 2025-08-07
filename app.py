import os
from dotenv import load_dotenv; load_dotenv()
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from backend.model import get_response

os.system("python backend/ingest_data.py")

app = Flask(__name__, template_folder='template')
CORS(app)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        if not data or "query" not in data:
            return jsonify({"response": "Please provide a valid query"}), 400
        
        query = data["query"]
        if not query.strip():
            return jsonify({"response": "Please enter a valid query"})
        
        response = get_response(query)
        return jsonify({"response": response})
    except Exception as e:
        print(f"Error in chat endpoint: {str(e)}")
        return jsonify({"response": "Sorry, I encountered an error processing your request. Please try again."}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)

