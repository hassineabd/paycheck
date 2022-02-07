"""Tiny Flask API around the calculator."""
from flask import Flask, jsonify, request

from paycheck.cli import to_dict

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/calc", methods=["POST"])
def calc():
    data = request.get_json(force=True)
    brut = float(data["brut"])
    cadre = bool(data.get("cadre", False))
    year = int(data.get("year", 2022))
    return jsonify(to_dict(brut, cadre, year))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
