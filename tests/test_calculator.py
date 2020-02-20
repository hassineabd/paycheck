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
