"""Formulas for the event-contract arbitrage checker.

Keep this file free of Streamlit code so every function can be tested with pytest.

Units and conventions (used everywhere in this file):
- An event contract pays $1 if its outcome happens and $0 if not.
- Prices are in dollars per contract (0.40 = 40 cents), strictly between 0 and 1.
- Fee rates are decimals (0.07, not 7). Taker fee per contract = rate * P * (1 - P).
- r is a continuously compounded annual rate as a decimal (0.04, not 4); T is in years.
- "Buying" means paying the ask. Selling a contract you do not own is done the way the
  venues do it: buy the opposite side (NO) at 1 - bid. Long YES + long NO = $1 for sure.
"""
from math import ceil, exp


def taker_fee(price: float, rate: float, contracts: int = 1, round_up: bool = False) -> float:
    """Taker fee in dollars for one order: rate * contracts * P * (1 - P).

    price: dollars per contract, 0 < price < 1. rate: decimal, >= 0. contracts: whole number >= 1.
    round_up: if True, round the order's fee up to the next whole cent (Kalshi's convention).
    """
    _check_price(price)
    if rate < 0:
        raise ValueError("fee rate must be zero or positive")
    if contracts < 1 or int(contracts) != contracts:
        raise ValueError("contracts must be a whole number of at least 1")
    fee = rate * contracts * price * (1.0 - price)
    if round_up:
        # round(…, 9) first, so 1.6800000000000002 (a float artefact) does not become 1.69
        fee = ceil(round(fee * 100, 9)) / 100
    return fee


def carry_cost(capital: float, r: float, T: float) -> float:
    """Interest given up on capital tied up until settlement: capital * (e^(rT) - 1), in dollars.

    capital in dollars; r annual decimal, continuously compounded; T in years (>= 0).
    """
    if capital < 0:
        raise ValueError("capital must be zero or positive")
    if T < 0:
        raise ValueError("time to settlement must be zero or positive")
    return capital * (exp(r * T) - 1.0)


def buy_set(
    prices: list[float],
    fee_rates: list[float],
    payout: float = 1.0,
    r: float = 0.0,
    T: float = 0.0,
    contracts: int = 1,
    round_up: bool = False,
) -> dict:
    """Buy one of each contract in a set that pays `payout` dollars for sure (per set).

    Examples: YES on venue A + NO on venue B for the same event (payout 1); every outcome of
    one Fed meeting (cut + hold + hike, payout 1).

    Returns dollars for the whole position (contracts sets):
      cost, gross (payout - cost), fees (list, one per leg), total_fees, carry, net,
      worst_case (both legs pay $0 because the venues settle differently: -(cost + fees)),
      breakeven_match (probability that the settlement rules match needed to break even,
      including the cost of carry).
    """
    if not prices:
        raise ValueError("the set needs at least one contract")
    if len(prices) != len(fee_rates):
        raise ValueError("one fee rate per price")
    for p in prices:
        _check_price(p)
    n = contracts
    cost = sum(prices) * n
    gross = payout * n - cost
    fees = [taker_fee(p, f, n, round_up) for p, f in zip(prices, fee_rates)]
    total_fees = sum(fees)
    carry = carry_cost(cost, r, T)  # on the premium tied up; fees are left out (small)
    net = gross - total_fees - carry
    worst_case = -(cost + total_fees)
    return {
        "cost": cost,
        "gross": gross,
        "fees": fees,
        "total_fees": total_fees,
        "carry": carry,
        "net": net,
        "worst_case": worst_case,
        "breakeven_match": breakeven_match_probability(net, worst_case - carry),
    }


def sell_set(bids: list[float], fee_rates: list[float], **kwargs) -> dict:
    """Sell one of each contract in a set of N outcomes where exactly one pays $1.

    Selling YES at the bid b is done by buying NO at 1 - b. The N NO contracts together pay
    N - 1 dollars for sure, so the gross edge is sum(bids) - 1 per set. Fees use P(1 - P),
    which is the same for b and 1 - b.
    """
    complements = [1.0 - b for b in bids]
    return buy_set(complements, fee_rates, payout=len(bids) - 1.0, **kwargs)


def breakeven_match_probability(net: float, worst_case: float) -> float:
    """Probability q that the venues settle the same way, at which the trade breaks even.

    q * net + (1 - q) * worst_case = 0  =>  q = -worst_case / (net - worst_case).
    Returns 1.0 when net <= 0: no confidence in the rules makes a losing trade worth it.
    """
    if net <= 0:
        return 1.0
    return -worst_case / (net - worst_case)


def _check_price(price: float) -> None:
    if not 0.0 < price < 1.0:
        raise ValueError("prices must be strictly between $0 and $1 per contract")
