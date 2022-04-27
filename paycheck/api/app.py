"""Flask API around the calculator."""
import decimal
from flask import Flask, jsonify, request

from paycheck.cli import to_dict
from paycheck.cotisations import REGISTRY
from paycheck.tax_brackets import available_years

app = Flask(__name__)


# Flask 2.0 deprecated app.json_encoder in favor of JSONProvider; for now just
# manually convert Decimal in our payloads (we don't use Decimal yet anyway).
def _to_native(obj):
    if isinstance(obj, decimal.Decimal):
        return float(obj)
    return obj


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
    data = request.get_json(force=True)
    brut = float(data["brut"])
    cadre = bool(data.get("cadre", False))
    year = int(data.get("year", 2022))
    d = to_dict(brut, cadre, year)
    deductible = sum(item["amount"] for item in d["cotisations"] if "deductible" in item.get("name", "").lower())
    return jsonify({**d, "deductible_total": round(deductible, 2)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


# Tiny in-memory cache for /calc -- purges on (brut, cadre, year) key
_CACHE = {}

def _invalidate_year(year):
    """Clear cache entries for a specific year (call when brackets change)."""
    global _CACHE
    _CACHE = {k: v for k, v in _CACHE.items() if k[2] != year}



def _cached_calc(brut, cadre, year):
    key = (round(brut, 2), bool(cadre), int(year))
    if key not in _CACHE:
        _CACHE[key] = to_dict(brut, cadre, year)
    return _CACHE[key]


from flask import send_file
from io import BytesIO
from paycheck import payslip


@app.route("/pdf", methods=["POST"])
def pdf():
    data = request.get_json(force=True)
    brut = float(data["brut"])
    cadre = bool(data.get("cadre", False))
    buf = BytesIO()
    # weasyprint needs a path or a stream; write to buf via temp str
    pdf_bytes = _render_pdf_bytes(brut, cadre)
    buf.write(pdf_bytes)
    buf.seek(0)
    return send_file(buf, mimetype="application/pdf",
                     as_attachment=True, download_name="paycheck.pdf")


def _render_pdf_bytes(brut, cadre):
    from weasyprint import HTML
    html = payslip.render_html(brut, cadre=cadre)
    return HTML(string=html).write_pdf()
