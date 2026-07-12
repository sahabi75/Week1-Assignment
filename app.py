from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")

def home():
    return jsonify({"message": "Hello, world"})

@app.route("/api/status")

def status():
    return jsonify({
        "status": "ok",
        "time": datetime.now().isoformat()
    })
    
if __name__ == "__main__":
    app.run(debug=True, port=3000)