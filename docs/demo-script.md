# Demo script: 5–7 minutes, every member speaks

Split the four parts among the team. Rubric criterion 6: explain the method and units, trace one
number to its check, change an input, and name a limitation.

| Part | Who | What to say and show | Time |
|---|---|---|---|
| 1. The question | [name] | Our presentation showed prices of related contracts sometimes don't add to \$1. This app asks: does that gap survive fees, carry and settlement risk? One line on AI use: built with Claude and Copilot, checked against our own hand calculations, reviewed by the critic. | 1 min |
| 2. Slide 6 in the app | [name] | Tab 1 opens on our slide 6 trade: Kalshi YES 40¢ + Polymarket NO 55¢. Walk the table: +5.00¢ gap, fees 1.68¢ and 0.99¢ (rate × P × (1−P)), carry 0.95 × (e^0.02 − 1) = 1.92¢, net +0.41¢: about 0.86% a year, less than a T-bill. | 1.5 min |
| 3. Change an input | [name] | Settlement risk: lose 97.67¢ to make 0.41¢, so you need 99.58% confidence the rules match (Cardi B case). Then set Venue B's ask to 28¢, Venue A to 70¢, both fees 0.07, rate 0: that is our slide 7 class question, net −0.88¢. Show the chart: fees are biggest at 50¢. | 1.5 min |
| 4. Evidence and limits | [name] | Tab 2: Fed cut/hold/hike asks add to 97¢, but net −2.01¢. Tests: 32 pass, checked against slides 6–7 by hand and identities (fee symmetric in P and 1−P, long + short = 0). One critic finding and what we did. Limits: assumes you fill at the quote; fee schedules change; worst case simplified. | 1.5 min |

## Likely questions (answer them yourselves first)
- Why is the fee P × (1 − P)? Where is it largest? (At 50¢: rate/4 = 1.75¢ on Kalshi.)
- Why continuous compounding for carry? What changes if T = 0?
- How do you "sell" a contract you don't own? (Buy NO at 1 − bid.)
- Why is a test against slide 6 independent of the code? (The numbers were worked out by hand
  before the code existed.) What can't the tests prove? (Current fee rates; fills at size.)
- Why are prediction-market contracts derivatives? (Cash-or-nothing digital options.)
