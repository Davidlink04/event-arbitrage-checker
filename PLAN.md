# PLAN.md

The team's working plan. Agents read and update this file, so a new session can pick up where
the last one stopped. Keep it short; replace old content instead of adding to it.

## Current goal
Complete targeted app robustness, validation, risk explanation, regression-test, and documentation
updates for the Dec 8, 2026 demo.

## Decisions so far
- 2026-12-07: prices in dollars per contract (0.40 = 40¢) inside `pricing.py`; the app takes cents.
- 2026-12-07: selling = buying the opposite side at 1 − bid, so one function (`buy_set`) covers both.
- 2026-12-07: carry on the premium only, continuous compounding, as on slide 6.
- 2026-12-07: fee rounding off by default to match slide 6; a sidebar option turns it on.
- 2026-12-07: no market data in the repo; all defaults hypothetical and labeled.
- 2026-12-08: the fee sensitivity chart reflects the selected order quantity and fee-rounding option.
- 2026-12-08: incomplete or duplicate outcome rows are rejected; event outcomes must be mutually
  exclusive and collectively exhaustive.
- 2026-12-08: display cash loss separately from economic loss (cash loss plus premium carry).
- 2026-12-08: break-even confidence uses only a two-state match/mismatch assumption; carry is the
  time value/opportunity cost on premium, not an upfront cash fee.
- 2026-12-08: README links David's and Colin's supplied own-account commits.
- 2026-12-08: regression tests cover zero-time positive profit, selected chart size and rounding,
  incomplete/duplicate rows, and cash versus economic loss; team Excel results are documented as
  prior spreadsheet verification, not a new Excel run.

## Next steps
1. Team members review the changes and run `pytest` before committing.
2. Deploy on share.streamlit.io and confirm the published app reflects these changes.
3. Run the critic in a fresh chat; log findings in AI_LOG.md section 2.
4. Run the examiner when ready; paste only its actual report in AI_LOG.md section 3.

## Open questions
- Are the default fee rates still current? Check Kalshi's and Polymarket's fee pages.
