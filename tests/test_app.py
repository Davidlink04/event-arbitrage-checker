"""Smoke tests: the app runs on its defaults and shows the slide 6 and slide 7 numbers."""
from streamlit.testing.v1 import AppTest


def metric(at, label):
    return next(m.value for m in at.metric if m.label == label)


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


def test_outcome_set_default_fed_meeting():
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    # Asks 20 + 70 + 7 = 97c: gross +3c; fees 3.05c and 6 months of carry make it a loss.
    # By hand: 3 - 3.0457 (fees, see test_pricing) - 0.97 x (e^0.02 - 1) = 3 - 3.0457 - 1.9595 = -2.01c
    assert metric(at, "Net per set, buying") == "-2.01¢"
    assert not at.exception
