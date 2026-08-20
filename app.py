from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route("/jwks.json", methods=["GET"])
def jwks():
    with open("jwks.json", "r") as f:
        return jsonify(json.load(f))

@app.route("/", methods=["GET"])
def home():
    return "Epic JWKS server is running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)