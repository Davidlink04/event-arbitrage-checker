"""App regression tests for the worked examples and requested edge cases."""
import json

import pytest
from streamlit.testing.v1 import AppTest
from streamlit.dataframe_util import convert_arrow_bytes_to_pandas_df


def metric(at, label):
    return next(m.value for m in at.metric if m.label == label)


def chart_net_edge(at, yes_ask_cents):
    chart = next(node for node in at._tree if node.type == "vega_lite_chart")
    spec = json.loads(chart.proto.spec)
    dataset_name = spec["layer"][0]["data"]["name"]
    dataset = next(item for item in chart.proto.datasets if item.name == dataset_name)
    data = convert_arrow_bytes_to_pandas_df(dataset.data.data)
    return data.loc[data["YES ask on venue A (¢)"] == yes_ask_cents, "Net edge (¢)"].item()


def test_app_shows_slide6_numbers():
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    assert not at.exception
    assert metric(at, "Net edge per contract") == "+0.41¢"           # slide 6
    assert metric(at, "Break-even confidence in rules") == "99.59%"
    assert any("survives" in s.value for s in at.success)


def test_app_slide7_class_question_loses_money():
    # Slide 7: sell YES at 30c on one venue and at 72c on the other, both fee rates 0.07, no carry.
    # Selling YES at 30c = buying NO at 70c; selling YES at 72c = buying NO at 28c. Same payoffs as
    # buying a 70c leg and a 28c leg that together pay $1, so we enter them as the two asks.
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    at.number_input(key="yes_ask").set_value(70.0)
    at.number_input(key="no_ask").set_value(28.0)
    at.number_input(key="rate_b").set_value(0.07)
    at.number_input(key="r").set_value(0.0).run()
    assert metric(at, "Net edge per contract") == "-0.88¢"
    assert metric(at, "Break-even confidence in rules") == "never worth it"
    assert any("does not survive" in e.value for e in at.error)


def test_no_gap_message():
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    at.number_input(key="yes_ask").set_value(45.0).run()
    assert any("No gap" in i.value for i in at.info)
    assert not at.exception


def test_zero_settlement_time_with_positive_net_edge_does_not_crash():
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    at.number_input(key="months").set_value(0).run()
    assert not at.exception
    assert metric(at, "Simple annualized net return") == "n/a"
    assert any("annualized return is unavailable at zero time to settlement" in s.value for s in at.success)


def test_fee_sensitivity_chart_uses_selected_size_and_fee_rounding():
    # Independent hand calculation: with five sets, the two order fees round to 9c and 5c,
    # leaving 2.2c net per contract at a 40c YES ask and fixed 5c gap.
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    at.number_input(key="contracts").set_value(5)
    at.checkbox(key="round_up").set_value(True)
    at.number_input(key="months").set_value(0).run()
    assert chart_net_edge(at, 40) == pytest.approx(2.2, abs=1e-12)
    at.number_input(key="contracts").set_value(1)
    at.checkbox(key="round_up").set_value(False).run()
    assert chart_net_edge(at, 40) == pytest.approx(2.33, abs=1e-12)


def test_incomplete_outcome_row_is_rejected():
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    at.session_state["set_table"] = {
        "edited_rows": {0: {"Ask (¢)": None}},
        "added_rows": [],
        "deleted_rows": [],
    }
    at.run()
    assert any("Every outcome row must include" in error.value for error in at.error)
    assert not any(metric.label == "Net per set, buying" for metric in at.metric)


def test_duplicate_outcome_names_are_rejected_case_insensitively():
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    at.session_state["set_table"] = {
        "edited_rows": {1: {"Outcome": " cut "}},
        "added_rows": [],
        "deleted_rows": [],
    }
    at.run()
    assert any("Outcome names must be unique" in error.value for error in at.error)
    assert not any(metric.label == "Net per set, buying" for metric in at.metric)


def test_outcome_set_default_fed_meeting():
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    # Asks 20 + 70 + 7 = 97c: gross +3c; fees 3.05c and 6 months of carry make it a loss.
    # By hand: 3 - 3.0457 (fees, see test_pricing) - 0.97 x (e^0.02 - 1) = 3 - 3.0457 - 1.9595 = -2.01c
    assert metric(at, "Net per set, buying") == "-2.01¢"
    assert not at.exception
