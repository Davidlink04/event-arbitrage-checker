# PLAN.md

The team's working plan. Agents read and update this file, so a new session can pick up where
the last one stopped. Keep it short; replace old content instead of adding to it.

## Current goal
The Dec 8, 2026 examiner practice is complete. Its report is recorded in AI_LOG.md section 3;
the uploaded Excel verification workbook is in the repository. No application code changed.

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
- 2026-12-08: a final critic review of commit 18bb7d4 found no material financial or functional
  error. Colin Michener supervised the review; ChatGPT-assisted code review and Excel verification
  are disclosed in AI_LOG.md. pytest passed all 38 tests.
- 2026-12-08: `Independent_Verification.xltx` was uploaded in commit 206c7ae; its formulas were not
  audited as part of the examiner practice.
- 2026-12-08: the examiner recovered summaries of the first five answers, not their verbatim
  wording. Colin answered question six. The shared practice score is 89.75/95; David and Colin
  each received 5 individual commit points, for 94.8/100 each.
- 2026-12-08: no application code was changed during the examiner report update.

## Next steps
1. Deploy on share.streamlit.io and confirm the published app reflects the current commit.
2. Re-check current venue fee schedules before presenting historical defaults as current.
3. Keep the Excel workbook and its formula trail available for independent review.

## Open questions
- Are the default fee rates still current? Check Kalshi's and Polymarket's fee pages.
- Does the committed Excel workbook include a sufficiently clear formula trail for another reviewer?
