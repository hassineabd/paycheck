# architecture

```
brut mensuel
   |
   v
[ cotisations.REGISTRY ]
   |
   +---> CSG / CRDS (assiette = 98.25% of brut)
   +---> Vieillesse plafonnee + deplafonnee
   +---> ARRCO T1 + T2
   +---> CEG T1 + T2
   +---> (cadre) APEC
   |
   v
total cotisations
   |
   v
net mensuel = brut - total
```

The `payslip` module renders this in text / html / pdf using jinja2 + weasyprint.

The `tax_brackets` module loads progressive IR brackets from `data/<year>_brackets.json`.
