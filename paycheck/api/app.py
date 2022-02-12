"""Flask API around the calculator."""
from flask import Flask, jsonify, request

from paycheck.cli import to_dict
from paycheck.cotisations import REGISTRY
from paycheck.tax_brackets import available_years

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/years")
def years():
    return jsonify({"years": available_years()})


@app.route("/cotisations")
def cotisations():
    return jsonify({
        "items": [{"name": c.name, "rate": c.rate, "deductible": c.deductible} for c in REGISTRY]
    })


@app.route("/calc", methods=["POST"])
def calc():
    data = request.get_json(force=True)
    try:
        brut = float(data["brut"])
        cadre = bool(data.get("cadre", False))
        year = int(data.get("year", 2022))
    except (KeyError, TypeError, ValueError) as e:
        return jsonify({"error": str(e)}), 400
    if brut < 0:
        return jsonify({"error": "brut must be >= 0"}), 400
    return jsonify(to_dict(brut, cadre, year))


@app.route("/breakdown", methods=["POST"])
def breakdown():
    """Same as /calc but groups deductible vs non-deductible."""
    data = request.get_json(force=True)
    brut = float(data["brut"])
    cadre = bool(data.get("cadre", False))
    year = int(data.get("year", 2022))
    d = to_dict(brut, cadre, year)
    deductible = sum(item["amount"] for item in d["cotisations"] if "deductible" in item.get("name", "").lower())
    return jsonify({**d, "deductible_total": round(deductible, 2)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


# Custom encoder so Decimal-like values serialize cleanly (we use float for now,
# but in case core swaps to Decimal later)
import decimal
import json
from flask.json import JSONEncoder


class CustomEncoder(JSONEncoder):
    def default(self, obj):
        if isinstance(obj, decimal.Decimal):
            return float(obj)
        return super().default(obj)


app.json_encoder = CustomEncoder
