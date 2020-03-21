from paycheck.calculator import ir_yearly


def test_ir_below_first_bracket():
    assert ir_yearly(8000) == 0.0


def test_ir_at_first_bracket_threshold():
    # right at 10064 -> still 0
    assert ir_yearly(10064) == 0.0


def test_ir_just_above_first_bracket():
    # 10065 -> 0.11 of 1
    assert ir_yearly(10065) == 0.11


from paycheck.cotisations import REGISTRY


def _by_name(name):
    return next(c for c in REGISTRY if c.name == name)


def test_csg_total_on_3000_brut():
    # 3000 * 0.9825 * 0.092 = 271.21
    csg_d = _by_name("CSG deductible").amount(3000)
    csg_nd = _by_name("CSG non-deductible").amount(3000)
    assert round(csg_d + csg_nd, 2) == 271.21


def test_vieillesse_plafonnee_above_pmss():
    # brut 4000 > PMSS 3428 -> capped on 3428
    cot = _by_name("Vieillesse plafonnee").amount(4000)
    assert cot == round(3428 * 0.069, 2)


def test_arrco_t2_zero_below_pmss():
    cot = _by_name("ARRCO T2").amount(2500)
    assert cot == 0.0


def test_brut_to_net_smoke():
    from paycheck.calculator import brut_to_net
    # smoke test: just ensure it returns something < brut and > 0
    n = brut_to_net(3000)
    assert 0 < n < 3000


def test_cadre_apec_amount():
    from paycheck.cotisations import cadre_extras
    extras = dict(cadre_extras(5000))
    # 5000 * 0.00024 = 1.20
    assert extras["APEC"] == 1.20
