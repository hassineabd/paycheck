# paycheck

French salary calculator. Brut to net with cotisations sociales + IR (impot sur le revenu).

[![tests: pytest](https://img.shields.io/badge/tests-pytest-blue)](#)
[![format: text|html|pdf|json|csv](https://img.shields.io/badge/output-text%7Chtml%7Cpdf%7Cjson%7Ccsv-green)](#)

## install
```bash
pip install -r requirements.txt
# or
pip install .
```

## quick start
```bash
python -m paycheck 3000                    # text
python -m paycheck 5000 --cadre            # cadre extras
python -m paycheck 3000 --format pdf --out payslip.pdf
python -m paycheck 3000 --format json
```

## features
- progressive IR brackets (per year, see `data/`)
- CSG (deductible / non-deductible), CRDS
- vieillesse (plafonnee + deplafonnee)
- ARRCO + CEG retraite complementaire (T1 + T2)
- cadre extras: APEC, prevoyance T1+T2
- tickets restaurant + mutuelle helpers
- payslip rendering: text, html, pdf
- multi-year projection with raises
- compare two scenarios

## supported years
`paycheck.tax_brackets.available_years()` -- currently `[2020]`. Drop a new
`<year>_brackets.json` in `data/` to add one.

## structure
```
paycheck/
  calculator.py       -- main brut->net, IR
  cotisations.py      -- registry of cotisations
  tax_brackets.py     -- year-aware brackets loader
  payslip.py          -- text/html/pdf renderers
  cli.py              -- argparse entry point
  compare.py          -- A/B scenario comparison
  projection.py       -- multi-year projection
  templates/          -- jinja2 templates
data/                 -- one JSON per year
tests/                -- pytest
```

## 2021 changes
- IR thresholds bumped (10084 / 25710 / 73516 / 158122)
- PMSS unchanged at 3428€/month
- PAS module added: `paycheck.pas.amount(net_imposable_monthly, taux_personnalise=...)`
- `--pas-rate` flag in cli for taux personnalise

## PAS modes
| mode             | when                                      | api                                                |
|------------------|-------------------------------------------|----------------------------------------------------|
| `taux neutre`    | default if employee has no rate           | `pas.taux_neutre(net_mensuel)`                     |
| `taux personnalise` | rate from impots.gouv.fr               | `pas.amount(net, taux_personnalise=0.052)`         |
| `taux individualise` | for couples with very different revenues | `pas.taux_individualise(brut_a, brut_b, taux_foyer)` |

## gui (tkinter)
```
python -m paycheck.gui
```
![gui](docs/screenshots/gui.png)

### gui controls
- `Brut mensuel` — monthly brut input
- `Cadre` — toggles cadre extras (APEC, prevoyance)
- `Calculer` — runs calc in a background thread (no freeze on big simulations)

## API
```bash
# local
python -m paycheck.api.app
# or via docker
docker compose up

# query
curl -X POST http://localhost:5000/calc \
  -H 'content-type: application/json' \
  -d '{"brut": 3000, "cadre": false, "year": 2022}'
```

OpenAPI spec: [paycheck/api/openapi.yaml](paycheck/api/openapi.yaml)
