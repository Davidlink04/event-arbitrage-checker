# Does the arbitrage survive? An event-contract arbitrage checker

MSF 8615 Derivatives, Villanova University · Team: David Link, Colin Michener, [add teammates]

**Live app:** [Streamlit link, once deployed]

## The question
Prediction-market prices sometimes break the no-arbitrage rules: YES on one venue plus NO on
another costs less than \$1, or all outcomes of one event (cut, hold, hike) cost less than \$1.
**Does that gap still make money after taker fees, the cost of tying up capital until settlement,
and the risk that two venues settle the same event differently?** The app builds on our November
2026 class presentation on prediction markets.

## Inputs and outputs
- **Inputs:** the quotes you would trade at (asks to buy, bids to sell, in cents), each venue's
  taker fee rate, the risk-free rate, time to settlement, number of contracts, and whether fees
  are rounded up to a whole cent per order.
- **Outputs:**
  - *Same event, two venues:* a line-by-line table (gross gap, each fee, carry, net edge, worst
    case if the venues settle differently), the net return a year, the break-even confidence that
    the settlement rules match, a verdict written from the numbers, and a chart of how the net
    edge changes with the price level for the same gap (fees peak at 50¢).
  - *All outcomes of one event:* gross and net edge from buying every outcome at the ask or
    selling every outcome at the bid.

## Data
**No market data.** Every default is a hypothetical quote taken from the worked examples in our
presentation (slides 6 and 7) or made up for the Fed example, and the app says so on screen.
Users type in their own quotes; nothing is downloaded or stored. There are no files in `data/`.

| Input | Default | Source | Observed or assumed? |
|---|---|---|---|
| Kalshi YES ask / Polymarket NO ask | 40¢ / 55¢ | Slide 6, hypothetical | Assumed |
| Fee rates | 0.07 (Kalshi), 0.04 (Polymarket politics) | Slide 6, from the venues' published fee schedules (Nov 2026) | Assumed; check current schedules |
| Risk-free rate, time to settlement | 4%, 6 months | Slide 6 | Assumed |
| Fed meeting bids/asks | Cut 18/20, Hold 68/70, Hike 5/7 | Made up for the example | Assumed |

## Method
- **No-arbitrage:** YES + NO pays \$1 for sure, and exactly one outcome of an event pays \$1, so
  each set should cost \$1 (Hull's law of one price, as in our futures arbitrage problems).
- **Gross gap:** buying, $1 - \sum \text{asks}$; selling, $\sum \text{bids} - 1$. Selling YES at bid
  $b$ is done by buying NO at $1-b$, which is how the venues let you go short.
- **Taker fee** per contract $= \text{rate} \times P \times (1-P)$, optionally rounded up to the cent.
- **Cost of carry** $= \text{cost} \times (e^{rT}-1)$, continuous compounding (Hull, Ch. 4).
- **Net edge** $=$ gross $-$ fees $-$ carry.
- **Settlement risk:** if the venues read the event differently, both legs can pay \$0 and we
  lose the cost and the fees. The break-even confidence $q$ solves
  $q \cdot \text{net} + (1-q) \cdot \text{worst case} = 0$.

## Tests
Run `pytest` (32 tests). Each compares the code with a number established independently:
- `tests/test_pricing.py`
  - **Slide 6 worked example** (hand calculation in our presentation): gross +5.00¢, fees
    1.68¢ and 0.99¢, carry 1.92¢, net +0.41¢, worst case −97.67¢, break-even confidence above 99.5%.
  - **Slide 7 class question** (hand calculation in our speaker notes): selling YES at 30¢ and
    72¢ collects \$1.02, fees 2.88¢, net −0.88¢.
  - **Fed set** (hand calculation in the test's comment): gross +3¢, fees 3.0457¢, net −0.0457¢.
  - **Identities and limits:** the fee is the same at P and 1 − P and largest at 50¢ (rate/4);
    zero fees and zero time give net = gross; long + short has no edge; carry ≈ capital × r × T
    for small rT; carry rises with r and T; the position scales with the number of contracts.
  - **Edge cases:** rounding \$1.68 must not become \$1.69 (float error); prices of 0, 1 or
    outside them, negative fee rates, zero contracts, negative time and empty sets are rejected.
- `tests/test_app.py`: the app runs and shows the slide 6 and slide 7 results and the right
  message when there is no gap.
- Tolerance: 1/100 of a cent. What the tests cannot show: whether the fee rates are current, and
  whether real order books have enough size at the quoted price.

The agent skill in `.agents/skills/check-the-numbers/` tells coding agents how to add checks like these.

## How to run
In a GitHub Codespace, or in VS Code on your laptop (first follow
[`docs/local-setup.md`](docs/local-setup.md); this also works where Codespaces are blocked):
```
pip install -r requirements.txt
pytest
streamlit run app.py
```
New to Streamlit? [`docs/streamlit.md`](docs/streamlit.md) explains how an app works (the script
reruns from top to bottom on every click), with caching, layout and deployment.

## Limitations
- Quotes are inputs, not live data: the app does not know whether the quotes are real or current.
- It assumes your whole size fills at the quoted price; deeper in the book prices are worse.
- Fee schedules change and differ by market category; the defaults are what we found in Nov 2026.
- The worst case (both legs pay \$0) is a simplification: mismatched rules could also make both
  legs pay \$1. Within one venue the settlement risk is small, so tab 2 does not apply it.
- Carry is charged on the premium paid, not on fees, and ignores interest some venues pay on
  balances. Withdrawal fees, gas fees and taxes are left out.
- Not investment advice: it is a teaching tool for the no-arbitrage argument.

## AI use
Built with AI assistance (Claude) and reviewed by the team; details, the critic review and
examiner practice are in `AI_LOG.md`.

## Team contributions
| Name | GitHub username | Main contributions |
|---|---|---|
| David Link | [username] | [e.g., formulas, tests and app] |
| Colin Michener | [username] | [e.g., README method and data sections] |
| [name] | [username] | [contribution] |

---|---|---|---|
| Kalshi YES ask / Polymarket NO ask | 40¢ / 55¢ | Slide 6, hypothetical | Assumed |
| Fee rates | 0.07 (Kalshi), 0.04 (Polymarket politics) | Slide 6, from the venues' published fee schedules (Nov 2026) | Assumed; check current schedules |
| Risk-free rate, time to settlement | 4%, 6 months | Slide 6 | Assumed |
| Fed meeting bids/asks | Cut 18/20, Hold 68/70, Hike 5/7 | Made up for the example | Assumed |

## Method
- **No-arbitrage:** YES + NO pays \$1 for sure, and exactly one outcome of an event pays \$1, so
  each set should cost \$1 (Hull's law of one price, as in our futures arbitrage problems).
- **Gross gap:** buying, $1 - \sum \text{asks}$; selling, $\sum \text{bids} - 1$. Selling YES at bid
  $b$ is done by buying NO at $1-b$, which is how the venues let you go short.
- **Taker fee** per contract $= \text{rate} \times P \times (1-P)$, optionally rounded up to the cent.
- **Cost of carry** $= \text{cost} \times (e^{rT}-1)$, continuous compounding (Hull, Ch. 4).
- **Net edge** $=$ gross $-$ fees $-$ carry.
- **Settlement risk:** if the venues read the event differently, both legs can pay \$0 and we
  lose the cost and the fees. The break-even confidence $q$ solves
  $q \cdot \text{net} + (1-q) \cdot \text{worst case} = 0$.

## Tests
Run `pytest` (32 tests). Each compares the code with a number established independently:
- `tests/test_pricing.py`
  - **Slide 6 worked example** (hand calculation in our presentation): gross +5.00¢, fees
    1.68¢ and 0.99¢, carry 1.92¢, net +0.41¢, worst case −97.67¢, break-even confidence above 99.5%.
  - **Slide 7 class question** (hand calculation in our speaker notes): selling YES at 30¢ and
    72¢ collects \$1.02, fees 2.88¢, net −0.88¢.
  - **Fed set** (hand calculation in the test's comment): gross +3¢, fees 3.0457¢, net −0.0457¢.
  - **Identities and limits:** the fee is the same at P and 1 − P and largest at 50¢ (rate/4);
    zero fees and zero time give net = gross; long + short has no edge; carry ≈ capital × r × T
    for small rT; carry rises with r and T; the position scales with the number of contracts.
  - **Edge cases:** rounding \$1.68 must not become \$1.69 (float error); prices of 0, 1 or
    outside them, negative fee rates, zero contracts, negative time and empty sets are rejected.
- `tests/test_app.py`: the app runs and shows the slide 6 and slide 7 results and the right
  message when there is no gap.
- Tolerance: 1/100 of a cent. What the tests cannot show: whether the fee rates are current, and
  whether real order books have enough size at the quoted price.

The agent skill in `.agents/skills/check-the-numbers/` tells coding agents how to add checks like these.

## How to run
In a GitHub Codespace, or in VS Code on your laptop (first follow
[`docs/local-setup.md`](docs/local-setup.md); this also works where Codespaces are blocked):
```
pip install -r requirements.txt
pytest
streamlit run app.py
```
New to Streamlit? [`docs/streamlit.md`](docs/streamlit.md) explains how an app works (the script
reruns from top to bottom on every click), with caching, layout and deployment.

## Limitations
[What the app cannot tell you. Which inputs are scenarios rather than observed prices?]

## AI use
[Short summary. Details in `AI_LOG.md`.]

## Team contributions
| Name | GitHub username | Main contributions |
|---|---|---|
| | | |

---

## Project objective: explain and verify
The team can explain what the app computes, why the method fits the question, and how each
displayed number was verified, and every member presents part of the group demo. The team is
responsible for the output, whoever or whatever wrote the code. The evidence: tests against
independent numbers (`tests/`) and `AI_LOG.md` (AI use, the critic's review, examiner practice),
scored against [`RUBRIC.md`](RUBRIC.md). Every member also makes at least one commit under their
own GitHub account (criterion 7).

## Files in this repository
| File | Who uses it | What it is for |
|---|---|---|
| `README.md` | You | This page: the question, data, method, checks, limitations and team |
| `AI_LOG.md` | You | How you used AI, the critic's findings and your fixes, and examiner practice |
| `RUBRIC.md` | You read it | How the app is graded |
| `AGENTS.md` | The agent | Standing rules it reads every session. Add a rule when it repeats a mistake |
| `PLAN.md` | The agent | Notes on the current task, so a new session can pick up where the last one stopped |
| `app.py`, `pricing.py`, `tests/`, `data/` | Code | The page, the formulas, the checks, the dated data files |
| `docs/` | You, when needed | Guides: [laptop setup](docs/local-setup.md), [coding agents](docs/agent-setup.md), [Streamlit](docs/streamlit.md), [git as a team](docs/git-and-teamwork.md) |

To read a `.md` file with its formatting: on github.com, click it. In a Codespace, right-click it
and choose **Open Preview** (Ctrl+Shift+V).

## Working with agents
Set up the agent you want with [`docs/agent-setup.md`](docs/agent-setup.md): GitHub Copilot (free
for students), Antigravity CLI, Codex or Claude Code. All of them read `AGENTS.md`. Use each tool's
built-in plan mode to plan a step. Two review helpers live in `.github/agents/`:
- `critic`: adversarial review in a new session; cannot edit files; findings go in `AI_LOG.md`
- `examiner`: asks practice questions for the group demo and scores them against `RUBRIC.md`

In Copilot, pick them from the agent menu. In other tools, start a new session and ask the agent
to read the file and follow it (`docs/agent-setup.md` has the prompt).

## Working as a team
See [`docs/git-and-teamwork.md`](docs/git-and-teamwork.md): pull before you start, one owner per
file, push when a piece of work is done, and what to do when git reports a merge conflict.
