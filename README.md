# paycheck

[![ci](https://github.com/hassineabd/paycheck/actions/workflows/ci.yml/badge.svg)](https://github.com/hassineabd/paycheck/actions/workflows/ci.yml)

French salary calculator. Brut to net with cotisations sociales + IR + PAS.
CLI, Tkinter GUI, REST API, React frontend, Docker, all in one.

## quick start
```bash
make install
make test
make api          # http://localhost:5000
make docker       # docker compose up

# cli
python -m paycheck 3000 --year 2022 --cadre
```

## frontend
```bash
cd frontend
npm install
npm start         # http://localhost:5173
```

## architecture
```
+-------------+      +--------------+
|  React UI   | ---> | Flask API    |
+-------------+      +------+-------+
                            |
                            v
                  +-------------------+
                  | core.computation  |  <-- pure, no IO
                  +---------+---------+
                            |
                  +---------+---------+
                  |  cotisations      |
                  |  tax_brackets     |
                  |  pas              |
                  +-------------------+
                            ^
                            |
                  +---------+---------+
                  |  data/<year>.json |
                  +-------------------+
```

## features
- progressive IR brackets (2020, 2021, 2022)
- cotisations: CSG (D + ND), CRDS, vieillesse, ARRCO, CEG
- cadre extras: APEC, prevoyance T1+T2
- PAS: taux neutre / personnalise / individualise
- output: text / html / pdf / json / csv
- ui: tkinter desktop + react web
- api: REST + OpenAPI spec
- docker compose, GitHub Actions CI

## supported years
2020, 2021, 2022. To add a year, drop `data/<year>_brackets.json`.
