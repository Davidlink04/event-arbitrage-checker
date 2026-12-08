"""Tests compare our formulas with numbers checked independently of this code.

Sources of the expected values:
- Slide 6 of our class presentation (Link and Michener, "Prediction markets", Nov 2026): a
  cross-venue trade worked out by hand. Quotes are hypothetical; fee rates from that slide.
- Slide 7 (speaker notes): the class question, worked out by hand.
- Hand calculations written out in the comments below.
- Identities and limits: fee symmetry, maximum fee at 50 cents, zero rates, long + short = 0.
"""
from math import exp

import pytest

from pricing import (
    breakeven_match_probability,
    buy_set,
    carry_cost,
    fee_sensitivity_curve,
    sell_set,
    taker_fee,
)

CENT = 0.0001  # tolerance: 1/100 of a cent, in dollars


# ---------- Slide 6: Kalshi YES ask 40c + Polymarket NO ask 55c, r = 4%, 6 months ----------
@pytest.fixture
def slide6():
    return buy_set([0.40, 0.55], [0.07, 0.04], payout=1.0, r=0.04, T=0.5)


def test_slide6_gross_gap(slide6):
    assert slide6["gross"] == pytest.approx(0.05, abs=CENT)          # +5.00 cents


def test_slide6_fees(slide6):
    assert slide6["fees"][0] == pytest.approx(0.0168, abs=CENT)      # 0.07 x 0.40 x 0.60
    assert slide6["fees"][1] == pytest.approx(0.0099, abs=CENT)      # 0.04 x 0.55 x 0.45


def test_slide6_carry(slide6):
    assert slide6["carry"] == pytest.approx(0.0192, abs=CENT)        # 0.95 x (e^0.02 - 1)


def test_slide6_net_edge(slide6):
    assert slide6["net"] == pytest.approx(0.0041, abs=CENT)          # +0.41 cents


def test_slide6_worst_case(slide6):
    assert slide6["worst_case"] == pytest.approx(-0.9767, abs=CENT)  # -97.67 cents


def test_worst_case_cash_and_economic_loss_match_excel_check():
    # Independent Excel verification recorded in README.md, for 100 contracts:
    # cash loss = -$97.67; carry = $1.919127; economic loss = -$99.589127.
    res = buy_set(
        [0.40, 0.55],
        [0.07, 0.04],
        r=0.04,
        T=0.5,
        contracts=100,
    )
    assert res["worst_case"] == pytest.approx(-97.67, abs=1e-6)
    assert res["carry"] == pytest.approx(1.919127, abs=1e-6)
    assert res["worst_case_economic"] == pytest.approx(-99.589127, abs=1e-6)


def test_slide6_breakeven_confidence(slide6):
    # Speaker notes: "you need over 99.5 percent confidence the rules match".
    # By hand, including carry:
    # (0.9767 + 0.0192) / (0.0041 + 0.9767 + 0.0192) = 0.9959
    assert slide6["breakeven_match"] == pytest.approx(0.9959, abs=0.0001)
    assert slide6["breakeven_match"] > 0.995


# ---------- Slide 7 class question: sell YES at 30c on one venue and at 72c on the other ----------
def test_slide7_sell_both():
    # Notes: selling both collects $1.02 and you owe $1, so +2 cents before costs.
    # Fees 0.07 x 0.30 x 0.70 = 1.47c and 0.07 x 0.72 x 0.28 = 1.41c; the trade loses about 0.88c.
    res = sell_set([0.30, 0.72], [0.07, 0.07])
    assert res["gross"] == pytest.approx(0.02, abs=CENT)
    assert res["total_fees"] == pytest.approx(0.0288, abs=CENT)
    assert res["net"] == pytest.approx(-0.0088, abs=CENT)
    assert res["breakeven_match"] == 1.0  # a losing trade is never worth the settlement risk


# ---------- Hand calculation: every outcome of one Fed meeting on one venue ----------
def test_fed_set_hand_calculation():
    # Asks: cut 20c, hold 70c, hike 7c; all on Kalshi (0.07); r = 0.
    # Gross: 1 - 0.97 = 3c. Fees: 0.07(0.20)(0.80) = 1.12c, 0.07(0.70)(0.30) = 1.47c,
    # 0.07(0.07)(0.93) = 0.4557c, total 3.0457c. Net: -0.0457c.
    res = buy_set([0.20, 0.70, 0.07], [0.07, 0.07, 0.07])
    assert res["gross"] == pytest.approx(0.03, abs=CENT)
    assert res["total_fees"] == pytest.approx(0.030457, abs=1e-6)
    assert res["net"] == pytest.approx(-0.000457, abs=1e-6)


# ---------- Identities and limits ----------
@pytest.mark.parametrize("p", [0.01, 0.2, 0.37, 0.5, 0.9])
def test_fee_is_symmetric(p):
    # P(1 - P) is the same for YES at p and NO at 1 - p.
    assert taker_fee(p, 0.07) == pytest.approx(taker_fee(1 - p, 0.07), abs=1e-12)


def test_fee_is_largest_at_50_cents():
    # P(1 - P) peaks at 0.25, so the fee peaks at rate / 4.
    assert taker_fee(0.5, 0.07) == pytest.approx(0.0175, abs=1e-12)
    assert all(taker_fee(p / 100, 0.07) <= 0.0175 + 1e-12 for p in range(1, 100))


def test_no_fees_no_carry_net_equals_gross():
    res = buy_set([0.40, 0.55], [0.0, 0.0], r=0.04, T=0.0)
    assert res["net"] == pytest.approx(res["gross"], abs=1e-12)


def test_long_plus_short_is_zero():
    # Buy YES at 40c and sell YES at 40c (= buy NO at 60c): a sure $1 for exactly $1, no edge.
    long_and_short = buy_set([0.40, 1 - 0.40], [0.0, 0.0])
    assert long_and_short["gross"] == pytest.approx(0.0, abs=1e-12)
    # Selling YES and NO at prices that add to $1 has no edge either.
    assert sell_set([0.40, 0.60], [0.0, 0.0])["gross"] == pytest.approx(0.0, abs=1e-12)


def test_carry_matches_simple_interest_for_small_rT():
    # Another method: for small rT, e^(rT) - 1 is close to rT.
    assert carry_cost(0.95, 0.04, 1 / 365) == pytest.approx(0.95 * 0.04 / 365, rel=1e-3)
    assert carry_cost(0.95, 0.0, 0.5) == 0.0
    assert carry_cost(0.95, 0.04, 0.0) == 0.0


def test_carry_rises_with_time_and_rate():
    assert carry_cost(0.95, 0.04, 1.0) > carry_cost(0.95, 0.04, 0.5)
    assert carry_cost(0.95, 0.05, 0.5) > carry_cost(0.95, 0.04, 0.5)


def test_position_scales_with_contracts():
    one = buy_set([0.40, 0.55], [0.07, 0.04], r=0.04, T=0.5)
    hundred = buy_set([0.40, 0.55], [0.07, 0.04], r=0.04, T=0.5, contracts=100)
    assert hundred["net"] == pytest.approx(100 * one["net"], abs=1e-9)


# ---------- Fee rounding (whole cents per order) ----------
def test_fee_rounds_up_to_whole_cent():
    assert taker_fee(0.40, 0.07, 1, round_up=True) == pytest.approx(0.02, abs=1e-12)  # 1.68c -> 2c


def test_fee_rounding_ignores_float_artefacts():
    # 0.07 x 100 x 0.40 x 0.60 = $1.68 exactly; it must not round to $1.69.
    assert taker_fee(0.40, 0.07, 100, round_up=True) == pytest.approx(1.68, abs=1e-12)


def test_breakeven_formula_by_hand():
    # q x 1 + (1 - q) x (-9) = 0  =>  q = 0.9
    assert breakeven_match_probability(1.0, -9.0) == pytest.approx(0.9, abs=1e-12)


def test_fee_sensitivity_uses_order_size_and_rounding():
    # Independent hand calculation from the stated fee formula: with a fixed 5c gap and five sets,
    # gross profit is 25c; YES fees round from 8.4c to 9c and NO fees from 4.95c to 5c.
    # Net is 11c total, or 2.2c per contract. With one unrounded set, it is 2.33c.
    rounded = dict(
        fee_sensitivity_curve(0.05, [0.07, 0.04], r=0, T=0, contracts=5, round_up=True)
    )
    unrounded = dict(
        fee_sensitivity_curve(0.05, [0.07, 0.04], r=0, T=0, contracts=1, round_up=False)
    )
    assert rounded[40] == pytest.approx(2.2, abs=1e-12)
    assert unrounded[40] == pytest.approx(2.33, abs=1e-12)


# ---------- Invalid inputs ----------
@pytest.mark.parametrize("p", [0.0, 1.0, -0.1, 1.2])
def test_rejects_prices_outside_0_and_1(p):
    with pytest.raises(ValueError):
        taker_fee(p, 0.07)


def test_rejects_bad_inputs():
    with pytest.raises(ValueError):
        taker_fee(0.4, -0.01)
    with pytest.raises(ValueError):
        taker_fee(0.4, 0.07, contracts=0)
    with pytest.raises(ValueError):
        carry_cost(0.95, 0.04, -1)
    with pytest.raises(ValueError):
        buy_set([], [])
    with pytest.raises(ValueError):
        buy_set([0.4, 0.5], [0.07])


def test_continuous_compounding_definition():
    # Hull's continuous compounding: $1 grows to e^(rT).
    assert carry_cost(1.0, 0.04, 0.5) == pytest.approx(exp(0.02) - 1, abs=1e-12)
