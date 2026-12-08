# PLAN.md

The team's working plan. Agents read and update this file, so a new session can pick up where
the last one stopped. Keep it short; replace old content instead of adding to it.

## Current goal
Event-contract arbitrage checker: does a gap survive fees, carry and settlement risk? Demo Dec 8, 2026.

## Decisions so far
- 2026-12-07: prices in dollars per contract (0.40 = 40¢) inside `pricing.py`; the app takes cents.
- 2026-12-07: selling = buying the opposite side at 1 − bid, so one function (`buy_set`) covers both.
- 2026-12-07: carry on the premium only, continuous compounding, as on slide 6.
- 2026-12-07: fee rounding off by default to match slide 6; a sidebar option turns it on.
- 2026-12-07: no market data in the repo; all defaults hypothetical and labeled.

## Next steps
1. Each teammate makes an own-account commit (see docs/demo-day-checklist.md).
2. Deploy on share.streamlit.io; put the link in the README.
3. Run the critic in a fresh chat; log findings in AI_LOG.md section 2.
4. Run the examiner; paste its report in AI_LOG.md section 3.

## Open questions
- Are the default fee rates still current? Check Kalshi's and Polymarket's fee pages.
