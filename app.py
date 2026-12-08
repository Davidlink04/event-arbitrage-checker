"""Streamlit user interface: does a prediction-market arbitrage survive fees, carry and settlement risk?

Run locally or in a Codespace with:  streamlit run app.py
Streamlit reruns this whole script on every click or input change. See docs/streamlit.md.
All formulas live in pricing.py; this file only reads inputs and shows results.
"""
import altair as alt
import pandas as pd
import streamlit as st

from pricing import buy_set, fee_sensitivity_curve, sell_set

st.set_page_config(page_title="Event-contract arbitrage checker", page_icon="⚖️")
st.title("Does the arbitrage survive?")
st.markdown(
    "A YES and a NO on the same event should cost \\$1 together, and all outcomes of one event "
    "should add up to \\$1. When quotes break that rule, this app works out whether the gap is "
    "still there **after taker fees, the cost of tying up capital, and the risk that two venues "
    "settle the same event differently**."
)
st.warning(
    "**Hypothetical quotes.** The default numbers are the worked examples from our class "
    "presentation, not live market data. Type in quotes you see on a venue to test them."
)


def money(x: float) -> str:
    return f"{'−' if x < 0 else '+'}${abs(x):,.2f}"


def cents(x: float) -> str:
    return f"{x * 100:+.2f}¢"


# ---------- Shared inputs ----------
with st.sidebar:
    st.header("Costs and size")
    r = st.number_input("Risk-free rate (% a year, continuous)", 0.0, 20.0, 4.0, 0.25, key="r") / 100
    months = st.number_input("Time to settlement (months)", 0.0, 36.0, 6.0, 0.5, key="months")
    T = months / 12
    contracts = st.number_input("Number of contracts (sets)", 1, 100_000, 1, 1, key="contracts")
    round_up = st.checkbox(
        "Round each order's fee up to the next cent",
        value=False,
        key="round_up",
        help="Kalshi rounds the fee on each order up to a whole cent. Our slide used unrounded "
        "fees, so this is off by default.",
    )
    st.caption(
        "Taker fee per contract = rate × P × (1 − P). Carry = cost × (e^(rT) − 1), the interest "
        "you give up while your money waits for settlement. This is an opportunity cost, not an "
        "up-front cash charge; carry applies to premiums only."
    )

tab1, tab2, tab3 = st.tabs(["Same event, two venues", "All outcomes of one event", "Method and checks"])

# ---------- Tab 1: YES on venue A + NO on venue B ----------
with tab1:
    st.subheader("Buy YES on one venue and NO on the other")
    c1, c2 = st.columns(2)
    with c1:
        name_a = st.text_input("Venue A", "Kalshi", key="name_a")
        yes_ask = st.number_input("YES ask on venue A (¢)", 1.0, 99.0, 40.0, 0.5, key="yes_ask") / 100
        rate_a = st.number_input("Venue A taker fee rate", 0.0, 0.5, 0.07, 0.005, format="%.3f", key="rate_a")
    with c2:
        name_b = st.text_input("Venue B", "Polymarket", key="name_b")
        no_ask = st.number_input("NO ask on venue B (¢)", 1.0, 99.0, 55.0, 0.5, key="no_ask") / 100
        rate_b = st.number_input("Venue B taker fee rate", 0.0, 0.5, 0.04, 0.005, format="%.3f", key="rate_b")

    res = buy_set([yes_ask, no_ask], [rate_a, rate_b], 1.0, r, T, int(contracts), round_up)
    n = int(contracts)

    table = pd.DataFrame(
        {
            "Line": ["Gross gap", f"{name_a} fee", f"{name_b} fee", "Cost of carry", "Net edge",
                     "Worst-case cash loss (both pay $0)",
                     "Worst-case economic loss (incl. carry)"],
            "Calculation": [
                f"1 − ({yes_ask:.2f} + {no_ask:.2f})",
                f"{rate_a:.3f} × {yes_ask:.2f} × {1 - yes_ask:.2f}",
                f"{rate_b:.3f} × {no_ask:.2f} × {1 - no_ask:.2f}",
                f"{yes_ask + no_ask:.2f} × (e^({r:.3f}×{T:.2f}) − 1)",
                "gross − fees − carry",
                "premium + fees leave cash",
                "cash loss + carry opportunity cost",
            ],
            "Per contract": [cents(v / n) for v in
                             [res["gross"], -res["fees"][0], -res["fees"][1], -res["carry"],
                              res["net"], res["worst_case"], res["worst_case_economic"]]],
            f"Total ({n:,} contract{'s' if n > 1 else ''})": [money(v) for v in
                                         [res["gross"], -res["fees"][0], -res["fees"][1],
                                          -res["carry"], res["net"], res["worst_case"],
                                          res["worst_case_economic"]]],
        }
    )
    st.dataframe(table, hide_index=True, width="stretch")

    m1, m2, m3 = st.columns(3)
    m1.metric("Net edge per contract", cents(res["net"] / n))
    yearly = (res["net"] / res["cost"]) / T * 100 if T > 0 else None
    m2.metric(
        "Simple annualized net return",
        f"{yearly:.2f}%" if yearly is not None else "n/a",
        help="(net ÷ cost) ÷ T, not compounded",
    )
    m3.metric(
        "Break-even confidence in rules",
        f"{res['breakeven_match']:.2%}" if res["net"] > 0 else "never worth it"
    )

    if res["gross"] <= 0:
        st.info(f"No gap: YES + NO costs {(yes_ask + no_ask) * 100:.1f}¢, at least \\$1. Nothing to trade.")
    elif res["net"] <= 0:
        st.error(
            f"The {res['gross'] / n * 100:.2f}¢ gap does not survive: fees and carry cost "
            f"{(res['total_fees'] + res['carry']) / n * 100:.2f}¢ per contract."
        )
    else:
        annualized_text = (
            f"about {yearly:.2f}% a year on {res['cost'] / n * 100:.0f}¢ invested"
            if yearly is not None
            else "annualized return is unavailable at zero time to settlement"
        )
        st.success(
            f"A {res['net'] / n * 100:.2f}¢ edge per contract survives fees and carry, {annualized_text}. "
            f"If the venues settle differently and both legs pay \\$0, the cash loss is "
            f"{-res['worst_case'] / n * 100:.2f}¢ per contract and the economic loss including carry "
            f"is {-res['worst_case_economic'] / n * 100:.2f}¢. The break-even rule-match confidence "
            f"is {res['breakeven_match']:.2%} under the two-state assumption described below."
        )

    st.markdown("##### Where in the price range do fees hurt most?")
    st.caption(
        f"Keeps your gap of {res['gross'] / n * 100:.1f}¢ fixed and moves the YES price. Fees scale with "
        "P × (1 − P), so they are largest near 50¢. The selected contract quantity and per-order "
        "fee-rounding setting are applied; the vertical axis is net cents per contract."
    )
    gap = 1 - (yes_ask + no_ask)
    rows = [
        {"YES ask on venue A (¢)": cents, "Net edge (¢)": net_cents}
        for cents, net_cents in fee_sensitivity_curve(
            gap, [rate_a, rate_b], r, T, n, round_up
        )
    ]
    if rows:
        chart_df = pd.DataFrame(rows)
        line = alt.Chart(chart_df).mark_line().encode(
            x=alt.X(field="YES ask on venue A (¢)", type="quantitative", scale=alt.Scale(domain=[0, 100]),
                    title="YES ask on venue A (¢)"),
            y=alt.Y(field="Net edge (¢)", type="quantitative", title="Net edge per contract (¢)"),
            tooltip=[alt.Tooltip(field="YES ask on venue A (¢)", type="quantitative"),
                     alt.Tooltip(field="Net edge (¢)", type="quantitative", format=".2f")],
        )
        zero = alt.Chart(pd.DataFrame({"y": [0]})).mark_rule(strokeDash=[4, 4]).encode(y="y:Q")
        point = alt.Chart(pd.DataFrame({"x": [yes_ask * 100], "y": [res["net"] / n * 100]})).mark_point(
            size=80, filled=True, color="red").encode(x="x:Q", y="y:Q")
        st.altair_chart(line + zero + point, width="stretch")

# ---------- Tab 2: every outcome of one event ----------
with tab2:
    st.subheader("Buy every outcome, or sell every outcome")
    st.markdown(
        "Enter every possible outcome exactly once. Outcomes must be **mutually exclusive and "
        "collectively exhaustive**: exactly one outcome pays \\$1. If the asks add up to less than "
        "\\$1, buy all of them. If the bids add up to more than \\$1, sell all of them (each sale is "
        "a NO bought at 1 − bid)."
    )
    default = pd.DataFrame(
        {
            "Outcome": ["Cut", "Hold", "Hike"],
            "Bid (¢)": [18.0, 68.0, 5.0],
            "Ask (¢)": [20.0, 70.0, 7.0],
            "Fee rate (decimal, 0.07 = 7%)": [0.07, 0.07, 0.07],
        }
    )
    st.caption("Default: a hypothetical Fed meeting on one venue. Add or delete rows for other events.")
    edited = st.data_editor(default, num_rows="dynamic", hide_index=True, key="set_table",
                            width="stretch")
    problems = []
    outcome_names = edited["Outcome"].astype("string").str.strip()
    incomplete = edited.isna().any(axis=1) | outcome_names.eq("").fillna(True)
    if incomplete.any():
        problems.append(
            "Every outcome row must include a unique outcome name, bid, ask, and fee rate; "
            "remove unused rows."
        )
    elif outcome_names.str.casefold().duplicated().any():
        problems.append("Outcome names must be unique; remove duplicate outcome rows.")
    elif len(edited) < 2:
        problems.append("Enter at least two outcomes.")
    elif not ((edited["Bid (¢)"] > 0) & (edited["Ask (¢)"] < 100) & (edited["Bid (¢)"] <= edited["Ask (¢)"])).all():
        problems.append("Each bid must be above 0¢, each ask below 100¢, and each bid at or below its ask.")
    elif (edited["Fee rate (decimal, 0.07 = 7%)"] < 0).any():
        problems.append("Fee rates cannot be negative.")
    elif (edited["Fee rate (decimal, 0.07 = 7%)"] > 0.5).any():
        problems.append("Fee rates cannot exceed 0.5 (50%).")
    if problems:
        st.error(" ".join(problems) + " No results shown.")
    else:
        bids = (edited["Bid (¢)"] / 100).tolist()
        asks = (edited["Ask (¢)"] / 100).tolist()
        rates = edited["Fee rate (decimal, 0.07 = 7%)"].tolist()
        kw = dict(r=r, T=T, contracts=int(contracts), round_up=round_up)
        buy = buy_set(asks, rates, 1.0, **kw)
        sell = sell_set(bids, rates, **kw)
        n = int(contracts)
        s1, s2 = st.columns(2)
        with s1:
            st.markdown(f"**Buy all** · asks add to {sum(asks) * 100:.1f}¢")
            st.metric("Gross per set, buying", cents(buy["gross"] / n))
            st.metric("Net per set, buying", cents(buy["net"] / n))
        with s2:
            st.markdown(f"**Sell all** · bids add to {sum(bids) * 100:.1f}¢")
            st.metric("Gross per set, selling", cents(sell["gross"] / n))
            st.metric("Net per set, selling", cents(sell["net"] / n))
        best = max(buy["net"], sell["net"])
        if buy["gross"] <= 0 and sell["gross"] <= 0:
            st.info("The quotes are consistent: asks add to at least \\$1 and bids to at most \\$1.")
        elif best <= 0:
            st.error("The prices break the rule, but fees and carry eat the whole gap.")
        else:
            st.success(f"A {best / n * 100:.2f}¢ edge per set survives fees and carry.")
        st.caption(
            "Model assumption: exactly one listed outcome settles at \\$1 and all others at \\$0. "
            "Outcomes must be mutually exclusive and collectively exhaustive. Within one venue the "
            "settlement-rule risk is small: all outcomes settle under one rulebook. "
            "Fees and carry use the same formulas as the first tab."
        )

# ---------- Tab 3: method ----------
with tab3:
    st.markdown(
        r"""
**The question.** A quote looks like free money: YES on one venue plus NO on another costs less than \$1,
or all outcomes of one event cost less than \$1. Does the trade still make money after costs?

**No-arbitrage rule** (as in our futures arbitrage problems): two positions with the same payoff must
cost the same. YES + NO pays \$1 for sure, so it should cost \$1.

**Formulas** (per contract, prices in dollars):
- Gross gap $= 1 - \sum \text{asks}$ (buying) or $\sum \text{bids} - 1$ (selling)
- Taker fee $= \text{rate} \times P \times (1-P)$ on each leg
- Cost of carry $= \text{premium} \times (e^{rT} - 1)$, continuous compounding (Hull, Ch. 4).
  It is the time value of money / opportunity cost of tying up the premium, not an up-front cash
  charge; fees are excluded from carry. The rate is annual and continuously compounded, and $T$
  is years.
- Net edge $=$ gross $-$ fees $-$ carry
- Worst-case cash loss $=$ premium plus fees if both legs pay \$0. Worst-case economic loss also
  includes the carry opportunity cost.
- Break-even rule-match confidence $q$ solves
  $q \cdot \text{net} + (1-q)\cdot\text{worst-case economic loss} = 0$. This is a **two-state
  assumption**: either both venues settle consistently and earn the modeled net edge, or they
  mismatch and both legs pay \$0. It is a break-even threshold, not a forecast of the actual
  probability; other mismatch outcomes are not modeled.

**Assumptions** (labelled, not observed):
- You get your whole size at the quoted ask (or bid); deeper size costs more.
- Fee rates are inputs; the defaults are from our November 2026 presentation. Check each venue's
  current fee schedule.
- Carry is charged on the premium paid; fees are paid up front and left out of carry.
- The worst case assumes both legs pay \$0. They could also both pay \$1; only the \$0 state is
  used in the two-state break-even calculation.

**Checks:** 38 pytest tests compare these formulas with the worked examples on slides 6 and 7 of our
presentation, a hand calculation for the Fed set, independently checked downside and sensitivity
examples, and identities (see the README).
"""
    )
