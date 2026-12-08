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
- **Date:** 2026-12-08
- **Version reviewed:** `206c7aeb296b522fce046159e5754ee4cce08812`
- **Roster:** David Link (`Davidlink04`); Colin Michener (`Cmichener21`)

**Practice scores only:** The instructor determines grades.

### Evidence limitations
- Saved history confirms five answer-and-feedback exchanges and preserves the examiner's summaries, but not the students' verbatim wording. The first five responses below are summaries, not quotations or reconstructions.
- Colin's answer to question six is recorded from his actual response after the Codespace stopped.
- The examiner did not run pytest, open the live app, or audit the Excel workbook. The repository includes `Independent_Verification.xltx`; its contents were not independently inspected for this report.
- The previous report's listed criterion scores totaled 87.5, not the stated 86.0. This report corrects that arithmetic.

### Recovered questions and answer summaries
1. **David — Financial purpose:** The saved examiner summary says the answer addressed whether a rule-based prediction-market gap remains profitable after fees, carry, and settlement mismatch.

   **Feedback:** The core purpose was correct; the examiner noted the need to distinguish break-even confidence from an actual settlement probability.

2. **Colin — Central calculation:** The saved summary records `5¢ − 1.68¢ − 0.99¢ − 1.92¢ = 0.41¢` per contract set.

   **Feedback:** Correct; keep formula values and displayed units consistent.

3. **David — Independent verification:** The saved summary records a slide-6 hand calculation, an Excel-style 100-contract check, and tests for hand examples and boundary cases.

   **Feedback:** Good limitations and independent-check description. The examiner did not run the tests.

4. **Colin — Changed input/failure case:** The saved summary records that zero time removes carry, changes net edge to 2.33¢, makes annualized return unavailable, and prevents incomplete or duplicate outcome rows from producing results.

   **Feedback:** The core changed-input and failure behavior was correct.

5. **David — Limitations and assumptions:** The saved summary records fill size, stale fee rates, simplified settlement mismatch, omitted costs, hypothetical quotes, and the distinction between observed and assumed inputs.

   **Feedback:** Strong answer; the Fed example is also explicitly hypothetical.

6. **Colin — Team decisions:** Colin said the team checked the app against slide 6 and 7 hand calculations and rebuilt the trade in Excel to avoid relying on the code to validate itself. He also said that, after the critic found carry was omitted from break-even confidence, the team showed both the cash loss (−97.67¢) and economic loss including foregone interest (−99.59¢), and based break-even on the economic loss.

   **Feedback:** Strong, specific answer connecting verification and a corrected financial assumption to the risks they addressed. The values are consistent with those documented in the README and AI log.

### Evidence inspected
- `RUBRIC.md`, `README.md`, and this AI log
- `pricing.py`, `app.py`, `tests/test_pricing.py`, and `tests/test_app.py` (inspected in the saved examiner session)
- Git history and the own-account commit links below
- `Independent_Verification.xltx` is present in the reviewed repository version; its contents were not audited

### Criteria 1–6
| Criterion | Level | Maximum | Awarded | Evidence and next step |
|---|---:|---:|---:|---|
| 1. Financial question, method, and correctness | 4 | 25 | 25.00 | The repository documents a bounded question, formulas, units, settlement-risk assumptions, and limitations; the saved practice summaries support the team's explanation. **Next step:** Continue distinguishing net edge, cash loss, economic loss, and break-even confidence. |
| 2. Independent verification and tests | 3 | 25 | 21.25 | The README records hand calculations, identities, boundary and invalid-input tests, Excel comparison values, and 38 passing tests. The workbook is now present, but was not audited here; the examiner did not run tests. **Next step:** Keep the workbook formula trail and reproducible test output easy to inspect, and update any documentation that still says the workbook is not checked in. |
| 3. Working app and reproducibility | 3 | 10 | 8.50 | The repository documents the Streamlit workflow, setup, input/output labels, invalid-input handling, and tests. The live app was not opened for this report. **Next step:** Prepare a screenshot or recording as a demo backup. |
| 4. Data, assumptions, and privacy | 4 | 10 | 10.00 | The README says there is no live market data, labels defaults hypothetical, identifies sources and units, and describes limitations. This report does not establish privacy compliance. **Next step:** Re-check fee schedules and market-size assumptions before presenting historical defaults as current. |
| 5. Agent supervision, critic review, and disclosure | 4 | 10 | 10.00 | The AI log records AI use, critic findings, team checks, fixes, and disagreements. The examiner practice includes the sixth answer and its feedback. **Next step:** Keep the reviewed version identified and record follow-up work prompted by this practice. |
| 6. Group presentation and demo | 4 | 15 | 15.00 | The saved summaries cover purpose, calculation, verification, changed inputs/failure handling, and limitations; Colin's actual sixth answer explains implementation decisions and their rationale. **Next step:** Rehearse tracing one displayed output through its check and assumptions during the demo. |

**Shared team subtotal:** **89.75 / 95**

### Criterion 7
| Student | GitHub username | Own-account commit link | Points |
|---|---|---|---:|
| Colin Michener | `Cmichener21` | https://github.com/Davidlink04/event-arbitrage-checker/commit/f945d1b02697116e9e88ca19cf7a80007eda2819 | 5 |
| David Link | `Davidlink04` | https://github.com/Davidlink04/event-arbitrage-checker/commit/72db2bf32d6f4da336d9f0432c8d525bdca6a18f | 5 |

**Colin's practice score:** 89.75 + 5 = 94.75 → **94.8 / 100**

**David's practice score:** 89.75 + 5 = 94.75 → **94.8 / 100**
