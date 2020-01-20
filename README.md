# paycheck

Compute French salary brut -> net, including IR via progressive brackets.

## install
```
pip install -r requirements.txt
```

## usage
```
python -m paycheck 3000      # 3000€ brut monthly
```

## status
- [x] basic brut->net (placeholder rate)
- [x] IR yearly computation
- [ ] real cotisations (CSG, CRDS, retraite, sécu...)
- [ ] PAS / quotient familial
