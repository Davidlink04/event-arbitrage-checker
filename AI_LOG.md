# AI log

Three records in one file: how you used AI, what the critic found, and your examiner practice. Add
rows as you go; the rubric (criterion 5) looks for this file.

## 1. AI use
One row per meaningful use, as the syllabus requires. It also shows which parts you need to be able
to explain at the demo.

| Date | Who | Tool and model | What we asked | What we kept or changed | How we checked it |
|---|---|---|---|---|---|
| 2026-12-07 | David Link | Claude (Opus 5.5, claude.ai) | Read the course template, rubric and our prediction-markets slides; propose an app that extends the presentation | Kept the idea: check whether a YES + NO or all-outcomes gap survives fees, carry and settlement risk. Bounded to hand-entered quotes, no live data | Checked the scope against RUBRIC.md |
| 2026-12-07 | David Link | Claude (Opus 5.5, claude.ai) | Write `pricing.py` (fees, carry, buy/sell a set, break-even confidence) with tests against our slide 6 and 7 numbers | Kept. Selling modeled as buying NO at 1 − bid, so one function covers both. Added a fee-rounding option (Kalshi rounds up per order) | 28 tests: slide 6 and 7 hand calculations, a Fed hand calculation, identities |.
| 2026-12-07 | David Link | Claude (Opus 5.5, claude.ai) | Write `app.py`: two tabs (two venues; all outcomes) plus a method tab | Kept; we asked for verdicts written from the numbers and a "hypothetical quotes" warning | 4 app smoke tests; opened the app and compared the table with slide 6 |
| 2026-12-07 | David Link | Claude (Opus 5.5, claude.ai) | Fill in README, PLAN.md and this log | Edited team names and contributions ourselves | Read through each section |
| 2026-12-07 | David Link | GitHub Copilot, critic agent (fresh chat) | Review pricing.py, app.py and the tests; try to make the numbers wrong | Four findings, all real (see section 2) | We checked each finding ourselves before fixing |
| 2026-12-07 | David Link | GitHub Copilot, Agent mode | Fix the four findings one at a time, show each diff, run pytest | Kept all four fixes | Read each diff; pytest 32 passed; checked 99.59% and the fee-rate error in the live app |
| 2026-12-08 |  | GitHub Copilot (VS Code; model not exposed) | Review the app and formulas for the requested robustness fixes, regressions, README commit links, and documentation of the team's Excel verification | Fixed the zero-time success crash; applied selected quantity and fee rounding to chart calculations; rejected incomplete and duplicate outcomes; distinguished cash and economic loss; clarified time value and the two-state break-even assumption. Recorded the existing Excel verification assistance without claiming a new workbook run or examiner result. | 38 pytest tests passed, including a rendered-chart check with five rounded contracts and checks against hand calculations and the Excel values already recorded in README.md |
| 2026-12-08 | Colin Michener | ChatGPT (code-review and Excel-verification assistance) | Supervise a final critic review of commit 18bb7d4, independently check recent fixes, and document the additional code review and spreadsheet verification | Colin supervised the review. The reviewer found no material financial or functional error in the commit. Recorded two documentation gaps and one minor documentation improvement: missing commit-specific critic/examiner records, lack of a reproducible workbook attachment, and a blank reviewer identity in the existing AI-use row | Independently recalculated the 100-contract slide-6 cash loss as -$97.67, carry as $1.919127, economic loss as -$99.589127, and break-even match confidence as 99.5891%; independently recalculated the rounded five-contract 40-cent sensitivity point as 2.20 cents per contract; pytest reported 38 passing tests |

## 2. Critic review
Run the critic agent in a **new chat session**, before each milestone and before the demo. Log every
finding, including the ones you decide not to fix, and say why. Check each finding yourself: a
second agent's opinion is not proof.

| Date | Commit reviewed | Finding | Severity (high/med/low) | What we did | Test added |
|---|---|---|---|---|---|
| 2026-12-07 | b15c625 | Break-even confidence left out the cost of carry (99.58% vs 99.59%) | Low | Fixed in 72db2bf: worst case minus carry in the break-even; cash worst case still −97.67¢ as on slide 6 | Slide 6 and app tests updated to 99.59% (hand calc: 0.9959) |
| 2026-12-07 | b15c625 | Tab 2 fee rate had no upper limit or unit; 7 instead of 0.07 gave nonsense | Medium | Fixed in 72db2bf: 0–0.5 limit and "(decimal, 0.07 = 7%)" label | None; we typed 7 in the live app and got the error |
| 2026-12-07 | b15c625 | "Net return a year" did not state its convention | Low | Fixed in 72db2bf: renamed "Simple annualized net return", help text (net ÷ cost) ÷ T | None (label only) |
| 2026-12-07 | b15c625 | README had a duplicated block from the template | Medium | Fixed in 72db2bf: removed the duplicate | None |
| 2026-12-08 | 18bb7d4 | Colin Michener supervised a final ChatGPT-assisted critic review. No material financial or functional error remained: the 100-contract slide-6 check independently matched cash loss -$97.67, carry $1.919127, economic loss -$99.589127, and 99.5891% break-even match confidence; pytest passed all 38 tests | None (no material code defect found) | No code change requested; application code was not edited | No test added; existing tests cover the fixes and independent calculations |
| 2026-12-08 | 18bb7d4 | Section 2 of AI_LOG.md did not yet contain a commit-specific review row, and section 3 remained pending rather than recording actual examiner evidence | Medium | Added this critic-review record; examiner section remains pending until the team runs the examiner | None |
| 2026-12-08 | 18bb7d4 | The README records independently checked Excel values, but no workbook or formula audit trail is stored in the repository | Medium | The README/AI log document the existing spreadsheet values and ChatGPT assistance; attaching or checking in a permitted workbook would make the Excel check directly reproducible | None; direct independent calculations and pytest provide the reproducible code checks |

## 3. Examiner practice
Before the demo, run the examiner agent with `RUBRIC.md` and paste its report here. Practice scores
do not determine grades.

- Date and commit reviewed:
- Team members (3-5), GitHub usernames, and own-commit links:
- Evidence inspected and evidence it could not see:

| Criterion | Level | Maximum | Awarded | Evidence and next step |
|---|---|---|---|---|
| 1. Finance | | 25 | | |
| 2. Verification | | 25 | | |
| 3. Working app | | 10 | | |
| 4. Data and privacy | | 10 | | |
| 5. Agent supervision | | 10 | | |
| 6. Group presentation and demo (practice) | | 15 | | |

| Student | GitHub username | Own-account commit link | Criterion 7 (5 or 0) |
|---|---|---|---|
| | | | |

Use the level conversion in `RUBRIC.md`. Mark evidence the examiner could not see "not assessed",
and report a complete total only when every criterion is assessed.
