# paycheck

Compute French salary brut -> net, with cotisations + IR.

## install
```
pip install -r requirements.txt
```

## usage
```
python -m paycheck 3000
python -m paycheck 3000 --year 2020
```

## cotisations supported
- CSG (deductible 6.8% + non-deductible 2.4%) on 98.25% of brut
- CRDS (0.5% on same assiette)
- Vieillesse plafonnee (6.9% on min(brut, PMSS)) + deplafonnee (0.4% on full brut)
- ARRCO T1 (3.15% T1) + T2 (8.65% T2 jusqu'a 8 PMSS)

## todo
- [ ] AGFF, APEC for cadres
- [ ] real chomage when applicable
- [ ] mutuelle / prevoyance
- [ ] PAS / quotient familial

## examples

```bash
# default text output
python -m paycheck 3000

# cadre
python -m paycheck 5000 --cadre

# html for printing
python -m paycheck 3000 --format html > payslip.html

# pdf
python -m paycheck 3000 --format pdf --out payslip.pdf
```

## output formats
- `text` (default): aligned table, easy to paste in email
- `html`: styled, printable
- `pdf`: via weasyprint
- `json`: machine-readable, useful for integration
- `csv`: spreadsheet-friendly
