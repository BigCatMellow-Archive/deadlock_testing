# When two reliable players produce an unreliable play

**Original analysis for the coach.** These are hypothetical decision problems. The model values are invented. One explicitly identified scoreboard supplies historical counts. The research below supports the methods and motivates the questions. It does not estimate the value of any Deadlock tactic.

A player forces an enemy to spend an escape ability. A teammate arrives to follow up. The interesting question is whether the ally arrives **on the occasions when the opening is still usable**. Their separate success rates can give the wrong answer even when both are measured perfectly.

## The value of overlap

Imagine a Deadlock attack near a Walker. A creates a firing angle by forcing an enemy off cover. B can use that angle only if ready before the defender regroups. Fix a common decision point and a short deadline. Compare committing now with staying on existing assignments. Assume no third option for the moment.

- An opening exists in 80 of 100 attempts. B is ready in 60 of the same 100 attempts.
- Both conditions are necessary and together sufficient. Their overlap earns 10 team value units. Every attempt costs 4.5 units elsewhere, including successful ones. Declining earns zero relative to that baseline.
- If *q* is the chance of overlap, the net is **10q − 4.5**. Committing beats declining above 45%.

| Possible record | Both | Opening only | B ready only | Neither | Mean net per attempt |
|---|---:|---:|---:|---:|---:|
| Badly synchronized | 40 | 40 | 20 | 0 | −0.5 |
| Independent events | 48 | 32 | 12 | 8 | +0.3 |
| Well synchronized | 60 | 20 | 0 | 20 | +1.5 |

All three rows fit the same two success rates. At most 60 attempts can have both events. At least 40 must overlap because 140 events have to fit into 100 attempts. In general the intersection lies between **max(0, a + b − 1)** and **min(a, b)** for marginal probabilities *a* and *b*. This follows from the [probability union bound](https://www2.stat.duke.edu/courses/Fall16/sta611.01/Lecture/Lecture02.pdf). Multiplying the two marginal rates assumes independence. Instead use **P(opening) × P(ready given opening)**. Here conditional readiness must exceed 45/80, or 56.25%.

**The diagnostic surprise.** In the first row, shifting ten of B's ready moments from failed openings to actual openings flips the net to +0.5 without improving either individual rate. In the independent row, adding readiness on all eight attempts where neither event occurred raises B's individual rate to 68% without adding a single catch. Even improving A can be wasted if all new openings occur while B is unavailable. This is an accounting possibility. The ability to predict or rearrange those moments is a separate empirical question.

**When the missing overlap does not matter.** If cost falls to 3, every row is profitable. If it rises to 7, none is. Collecting finer timing data is useful for this binary decision only where uncertainty could cross the threshold. A cheaper third plan can still beat both.

## A real scoreboard puts a limit on the story

**Reported competitive play.** In the [11 December 2026 Deadlock Night Shift 6 APAC final](https://edl.gg/events/deadlock-night-shift-6-apac/series/grand-final-1-deadlock-night-shift-6-apac-template-grand-final), Team Focus recorded 67 kills over two games. FONO had 17 kills and 24 assists. Egg Man had 6 kills and 44 assists. These are series totals.

**Derived result.** Assuming each kill or assist credits a player once on a particular team kill, FONO had credit on 41 and Egg Man on 50. Together that is 91 credits spread over 67 kills. They must share credit on **at least 24** and **at most 41**. The endpoints give two very different pictures compatible with those counts.

| Shared credit | FONO alone of the pair | Egg Man alone of the pair | Neither |
|---:|---:|---:|---:|
| 24 | 17 | 26 | 0 |
| 41 | 0 | 9 | 17 |

Even the lower bound can look impressive. It is forced by the totals. Shared credit need not mean that one created the other's chance. Both could have benefited from a third player's intervention. And this calculation starts from kills, omitting every failed opening and useful concession. **Do not put 24/67 or 41/67 into the attack model above.** Its denominator is attempts and its events are an opening and readiness.

**What would separate the stories?** Start before a side commits. Track the target's remaining defenses, which player first removes one, when a second can act, and whether a third player prevents reinforcement. Include targets that escape and attacks declined. Compare similar states where the presumed enabler cannot intervene. Even a full event log with exact shared credits would leave this question open.

## Why the opponent belongs in the calculation

A hidden common cause can create the overlap. For example, when defenders are split, A can threaten from cover and B can travel freely. When defenders are together, both fail. Strong overlap alone cannot establish exceptional teamwork.

Now suppose defenders can see B leave lane. They can move earlier, hide the target or send help. **P(opening given that B moved)** measured among past attempts need not equal the chance of an opening if B starts moving on every opportunity. The original sample may consist entirely of unusually favorable starts. The opponent may also adapt.

| Proposed change | What would make it work | What could defeat it |
|---|---|---|
| Announce the intended play earlier | The ally learns in time to reposition without revealing the plan | The ally was already ready, or moving now reveals the approach |
| Wait for confirmation | A avoids paying for attempts when B cannot contribute | Confirmation arrives after the defender's escape is restored |
| Use a less damaging setup | A longer opening leaves more time for B | Reduced damage lets the target survive until help arrives |
| Leave B on the other lane | A can take the abandoned space without chasing | A needed B's visible presence to make the threat credible |

Treat these as distinct strategies. Recalculate the cost and opponent's reply for each. An invisible arrival can surprise an opponent. A visible one can make the opponent concede without a fight. The second can score zero coordinated kills while accomplishing more. See [information and commitment](Strategic_Models.md#6-information-and-commitment).

## Why nobody moves first

Consider a separate simultaneous game. Each cell gives the **same** payoff to both allies. The opponent's response is held fixed.

| A / B | B commits | B holds |
|---|---:|---:|
| A commits | 6 | −4 |
| A holds | −4 | 2 |

Both committing and both holding are Nash equilibria. Neither player benefits from switching alone at either outcome. If A believes B commits with probability *p*, committing offers **10p − 4** and holding offers **2 − 6p**. A commits above **3/8**. Perfect agreement about the rewards does not settle beliefs about a teammate.

A signal useful to both can move them across the threshold. It can fail when nobody believes it, one player never receives it or the response is too late. If A can instead wait to observe B's irreversible move without paying any cost, A can match B. Under that new sequence a forward-looking B prefers to commit. This is a different game. If waiting consumes the opening, the apparent solution disappears.

**Evidence boundary.** [Laboratory research on coordination](https://link.springer.com/article/10.1007/s11238-017-9617-9) found that communication or visible first moves had limited effects after a history of low effort in a particular minimum-effort game. That experiment has different payoffs. In [three competitive League games](https://journals.sagepub.com/doi/10.1177/15553434261489633), researchers used recordings and 15 video-cued interviews with five players to classify decisions and examine teammate communications. Neither source identifies how often a Deadlock player should signal or estimates this toy threshold.

## From individual advantage to a repeated team advantage

Consider the [Faker and Oner sequence](MOBA_Game_Theory.md#e-creating-a-teammates-easy-play). Oner's account supports a forced escape and a useful call. It does not show which alternative would have worked, or how often comparable setups went unused.

A transferable hypothesis is that an expert can **reduce how precise a teammate has to be**. For example, suppose an ally's first meaningful effect can arrive between seconds 4 and 7. A setup lasting through second 5 helps some arrivals. A setup lasting through second 8 covers them all. A different improvement that makes arrivals fall between seconds 2 and 4 also suffices. Once one solves this timing problem, the other may add no more catches. In contrast, moving an arrival from 9 to 7 and extending a window from 5 to 8 are valuable only together if arrival is otherwise fixed at 9 and the catch is all that matters.

This distinction changes the research priority. If the two improvements substitute for one another, compare their costs. If both are required, evaluating one in isolation can wrongly discard it. A later benefit counts as feedback only if the conversion improves a future opportunity, for example by denying defenders a safe route the next time. If the opponent simply changes routes at no cost, the chain stops.

**Testable prediction.** A longer setup should help most when allies often arrive just outside the original window. The effect should be small when allies were already early or cannot reach even the longer window. Faster defenders can shorten both windows. Look for a shift in [paired arrival and closure times](Replay_Evidence.md#review-a-handoff), including declined plays. Compare lost pressure elsewhere. A highlight reel cannot test the prediction.
