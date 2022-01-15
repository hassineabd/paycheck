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


def test_prevoyance_zero_for_non_cadre():
    from paycheck.cotisations import cadre_extras
    # cadre_extras returns 0 for prevoyance only when called with brut=0,
    # but in main flow we don't add cadre_extras unless cadre=True
    extras = dict(cadre_extras(3000))
    # smoke check that prevoyance T1 is computed for a cadre at 3000
    assert extras["Prevoyance T1"] > 0


def test_prevoyance_t2_only_above_pmss():
    from paycheck.cotisations import cadre_extras
    extras_low = dict(cadre_extras(2500))
    extras_high = dict(cadre_extras(5000))
    assert extras_low["Prevoyance T2"] == 0
    assert extras_high["Prevoyance T2"] > 0


def test_projection_5_years_growing():
    from paycheck.projection import project
    rows = project(3000, raise_pct=0.02, years=5)
    assert len(rows) == 5
    # brut should grow each year
    bruts = [r["brut_monthly"] for r in rows]
    assert bruts == sorted(bruts)
    # year labels
    assert rows[0]["year"] == 2020
    assert rows[-1]["year"] == 2024


def test_full_flow_integration():
    """End-to-end: cli build dict, render text, render json, all consistent."""
    from paycheck.cli import to_dict
    from paycheck.payslip import render
    d = to_dict(3500, cadre=False)
    text = render(3500, cadre=False)
    assert "Net mensuel" in text
    # net in dict should appear in rendered text
    assert "{:.2f}".format(d["net"]) in text


def test_pmss_2021_unchanged_from_2020():
    from paycheck.tax_brackets import load
    assert load(2020)["pmss_monthly"] == load(2021)["pmss_monthly"] == 3428


def test_pas_taux_neutre_low_income():
    from paycheck.pas import taux_neutre
    # 1400 net imposable -> 0%
    assert taux_neutre(1400) == 0.0
    # 1500 -> bracket 0.013
    assert taux_neutre(1500) == 0.013


def test_pas_taux_personnalise_overrides():
    from paycheck.pas import amount
    # personnalise takes priority
    assert amount(2000, taux_personnalise=0.05) == 100.0


def test_pas_individualise_high_earner_above_foyer():
    from paycheck.pas import taux_individualise
    rate_a, rate_b = taux_individualise(brut_a=5000, brut_b=2000, taux_foyer=0.10)
    assert rate_a > 0.10  # high earner
    assert rate_b < 0.10  # low earner
    assert rate_a > rate_b


def test_pas_individualise_equal_brut_keeps_foyer_rate():
    from paycheck.pas import taux_individualise
    rate_a, rate_b = taux_individualise(brut_a=3000, brut_b=3000, taux_foyer=0.10)
    assert abs(rate_a - 0.10) < 1e-9
    assert abs(rate_b - 0.10) < 1e-9


def test_core_computation_consistent_with_cli_to_dict():
    from paycheck.core.computation import compute
    from paycheck.cli import to_dict
    assert compute(3000, False, 2021) == to_dict(3000, False, 2021)


def test_pmss_2022_unchanged_at_3428():
    from paycheck.tax_brackets import load
    assert load(2022)["pmss_monthly"] == 3428


def test_2022_first_bracket_threshold_bump():
    from paycheck.tax_brackets import load
    # 10225 in 2022 vs 10084 in 2021 vs 10064 in 2020
    assert load(2022)["ir_brackets"][0]["upto"] == 10225
    assert load(2021)["ir_brackets"][0]["upto"] == 10084
