from paycheck.calculator import ir_yearly


def test_ir_below_first_bracket():
    assert ir_yearly(8000) == 0.0


def test_ir_at_first_bracket_threshold():
    # right at 10064 -> still 0
    assert ir_yearly(10064) == 0.0


def test_ir_just_above_first_bracket():
    # 10065 -> 0.11 of 1
    assert ir_yearly(10065) == 0.11
