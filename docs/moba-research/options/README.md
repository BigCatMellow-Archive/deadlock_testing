# When is it worth keeping a move in reserve?

**Decide what can be assigned early and what still needs to be learned.** A team can settle who will respond before settling where that player will go. Waiting to choose a target can be valuable. Waiting to decide whose job it is can consume the very time needed to act.

We tested one proposed trigger in competitive Deadlock. Suppose a player waits for confirmation that the first Rejuvenator crystal has been claimed before starting a response. Across 18 recorded three-crystal sequences, the second claim appeared in the same displayed second as the first or the next second **16 times**. A response requiring two full seconds from that confirmation would already be too late for the second claim on those recorded paths, under the clock assumptions below.

This tests the timing of a proposed explanation. It cannot tell us whether anyone deliberately waited. The original premise that exceptional players routinely pass up good actions to keep options open remains unverified.

[Research index](../README.md) · [Game manifest](games.csv) · [Claim times](claims.csv) · [Methods and sources](#methods-and-sources)

## The first claim can be a late signal

Under the documented [Midboss](https://deadlock.wiki/Mid_Boss) and [Rejuvenator](https://deadlock.wiki/Rejuvenator) rules, killing Midboss and claiming its three crystals are separate events. Both teams may claim crystals after they descend. A claim requires a [heavy melee with a wind-up](https://deadlock.wiki/Melee_attack). The descent, an approaching opponent and an ally beginning a claim can therefore provide earlier cues than the first completed claim. The public logs below start at completion. They omit those earlier decisions.

The sample covers eight games from two [Night Shift APAC events](#match-locators). The unit is one set of three claims. A split means both sides received at least one crystal. A sweep means one side received all three.

| Sample | Charted games | Sequences | Splits | Second claim at least 2 displayed seconds later | Last claim at least 2 displayed seconds later |
|---|---:|---:|---:|---:|---:|
| Night Shift 6, initial sample | 5 of 5 | 13 | 6 | 2 | 6 |
| Night Shift 5, comparison | 3 of 6 | 5 | 3 | 0 | 2 |
| Combined | 8 of 11 | 18 | 9 | 2 | 8 |

**The missing games matter.** All three earlier qualifier scoreboards loaded without usable timelines. Their claim counts are unknown. We checked the preceding event after inspecting Night Shift 6, with the two-second comparison chosen before inspecting Night Shift 5. This is an exploratory check across overlapping teams.

### An apparent rule that failed immediately

In the four Night Shift 6 splits with a uniquely earlier side on the displayed clock, that side took two crystals in total. Both comparable splits in [game one of the preceding final](https://edl.gg/events/deadlock-night-shift-5-apac/series/grand-final-1-deadlock-night-shift-5-apac-template-grand-final?match=match-1) went the other way.

| Match and episode | OT claims | AUSKR claims | Result |
|---|---|---|---|
| 148454807, first | 18:26 | 18:27, 18:27 | OT displayed first, AUSKR took two |
| 148454807, second | 26:25, 26:27 | 26:24 | AUSKR displayed first, OT took two |

The pattern reversed across events. Within that final the teams traded places, and the earlier side took only one crystal both times. Three other splits across the full sample have both sides on the earliest displayed second. We assign no first side in those ties.

The four initial successes could reflect prior control, more players in position, or chance. The exceptions rule out a guarantee. They also illustrate why a strategy that concedes one crystal to secure two is **possible**. Calling either play an intentional concession would require earlier positioning and communication evidence. The timestamps do not identify the team that killed Midboss.

### How much time was actually available?

| Gap from first claim on EDL clock | Second claim | Third claim |
|---|---:|---:|
| Same displayed second | 8 | 2 |
| 1 second | 8 | 8 |
| 2 seconds | 2 | 5 |
| 3 seconds | 0 | 3 |

Suppose all three claims share the same clock and each label represents a half-open one-second interval. A gap of one displayed second can mean almost no elapsed time or almost two seconds. A gap of two can mean just over one second or nearly three. For a response that takes **two full seconds**, the clock gives these bounds.

| Intended completion | Too late on the recorded path | Ambiguous | Enough elapsed time on the clock |
|---|---:|---:|---:|
| By the second claim | 16 | 2 | 0 |
| By the third claim | 10 | 5 | 3 |

We chose two seconds for a sensitivity test. Actual reaction times are unknown. With a one-second requirement the second-claim counts become 8 too late, 8 ambiguous and 2 with enough elapsed time. The conclusion depends on the duration of the entire response. Chart compression, event-specific reporting delays or inconsistent clocks could invalidate the bounds.

The first outcome being visible is an optimistic starting point. Recognition, communication, movement and execution may consume time. Having time on the clock also says nothing about reach or opposition. Conversely, a player could already be in motion or could interrupt an opponent and thereby change the original deadline. These are bounds on fitting a new action into the observed sequence. Other strategies could change the sequence.

## The decision before the signal

Consider a teammate near the pit who could attempt a second claim or interrupt an opponent to protect an ally. The important question is which of those actions will still work **after** the next cue. One useful comparison is to hold position and observe. Another is to move toward a point from which both actions remain reachable. They can have different travel costs, visibility and effects on the opponent.

The following models are illustrative. Their units, accuracy and probability assumptions come from no match in the sample.

### What is information worth?

Suppose the correct task is either claim or protect, equally likely. The right choice earns 4 team units, the other earns zero. Choosing now earns 2 in expectation. A private cue identifies the right task with 80% accuracy in each state. If both actions remain available, following it earns 3.2. The **gross value of the cue is 1.2**.

Two changes expose the limits.

- If the prior probability of claim being correct is 90%, even a cue favoring protection leaves claim more likely. The weights after that cue are 0.9 × 0.2 = 0.18 for claim and 0.1 × 0.8 = 0.08 for protect. The best policy always claims. The cue changes the belief and adds zero to the decision.
- Return to equal priors. Suppose both actions remain usable with probability s independent of the cue and state. Otherwise waiting earns zero. With no separate cost, waiting beats acting now only if **3.2s > 2**, or **s > 5/8**. If only one action expires, compute its loss separately. The fraction of recorded claims with long gaps is not s.

This is [expected value of information](https://ocw.mit.edu/courses/ids-333-risk-and-decision-analysis-fall-2021/mit_ids_333f21_lec9.pdf#page=4), evaluated by choosing the best remaining action for each observation. Free, private information is weakly beneficial when it can be ignored and the choices and consequences are unchanged. Waiting changes those conditions. [McDonald and Siegel](https://www.nber.org/papers/w1019) model the value of deferring irreversible investment. The transferable idea is that commitment sacrifices future choice. Their financial thresholds have no interpretation as MOBA timers.

### What if opponents recognize the hesitation?

An opponent may deliberately close a window. [Fudenberg and Tirole](https://doi.org/10.2307/2297660) analyze preemption in timing games. Here is a separate, finite example to isolate that strategic difference. The entries are our team's utility. Assume the opponent minimizes it.

| Our assignment | Opponent plays cautiously | Opponent rushes |
|---|---:|---:|
| Assign immediately | 2 | 3 |
| Reserve the decision | 3.2 | 0.8 |

Assume an early assignment punishes a rushed entry and earns 3. Under a rush, a reserved decision survives only one quarter of the time, giving 3.2 × 0.25 = 0.8. These are invented effects. Different payoff orderings can reverse the result.

- **Fixed behavior.** Against a rush frequency r, immediate assignment earns 2 + r and reserve earns 3.2 − 2.4r. Reserve wins below **6/17**. This assumes r stays fixed when we change behavior.
- **Mutual adaptation.** If neither side sees the other's current choice, the zero-sum equilibrium assigns early with probability 12/17 and rushes with probability 6/17. Either opponent action then gives the assigning team 40/17. The [tests](test_options.py) check both indifference equations.
- **Visible commitment.** If the opponent can observe the assignment in time to respond, the opponent can hold immediate assignment to 2 and reserve to 0.8. The best guarantee becomes 2. If teammates need to know the assignment, a private call and a public movement can have different costs.

These probabilities demonstrate the consequences of changing information and response rules. They are not recommended play frequencies. With coordination costs, conflicting preferences or imperfect observation, this matrix is incomplete.

## Who should keep the option?

A player can keep their own choices open while making a teammate's choices worse. Suppose two players must divide one claim and one protection job before a deadline. If each independently chooses claim with probability p, the chance they fill both roles is **2p(1 − p)**, at most one half. A reliable assignment fills both with certainty when both are capable. Equal individual probabilities and independent choices are essential assumptions. Distinct roles, a shared convention or a visible cue can remove the problem.

**Proposed Deadlock policy to test.** Assign a primary claimant before the crystals land. Give the second player a conditional job. Protect if the threatened approach becomes reachable by an enemy, otherwise take an available crystal. Set a fallback before the last time the slower action can start. Compare with immediate double claiming and with waiting for the first confirmed claim. A fast, safe double claim can beat this proposal. A reserve player who cannot both observe the approach and reach a crystal has no such option.

**Transfer to Faker and other MOBAs.** [Faker described Wolf calling an initiation against EDG in 2017](https://www.invenglobal.com/articles/3115/skt-faker-on-game-breaking-teamfight-wolf-said-hes-going-to-initate-and-we-followed-up). [Oner credited Faker with forcing Flash and calling the follow-up in 2024](https://www.invenglobal.com/articles/18773/t1-keria-on-reaching-4000-assists-it-was-possible-because-i-played-alongside-great-players). These accounts document coordination in opposite directions. Neither establishes deliberate waiting. A transferable hypothesis is that a timely call lets a teammate prepare a response before the event is obvious. In a lane rotation, a teammate can start moving to a junction while retaining both the defense and the objective route. Test both arrival orders with the [two-lane scheduling model](../pressure/README.md#a-one-second-change).

**Why skill could reverse the result.** An organized team might shorten recognition and coordination time enough to use a later cue. An organized opponent might close the same window earlier. A novice can also appear patient simply because the cue was missed. Compare actual cue-to-action times, remaining routes and duplicate assignments within similar states. Neither rank nor time spent holding an ability distinguishes these explanations.

## How to test deliberate restraint

1. Sample opportunities before outcomes, including abandoned attempts. Freeze the last moment two actions remain feasible. Record player perspective, ally assignments, visible opponents, route, cooldowns and uncertainty about deadlines.
2. Before revealing the outcome, ask independent reviewers to specify the cue, the action after each possible cue and the fallback if it never comes. If every cue leads to the same move, the information explanation needs another mechanism.
3. Record cue time, first observable commitment, first irreversible cost and completion separately. Compare a deadline with the full path from cue to effect. A cue after commitment cannot explain the original decision. An earlier team call may explain it instead.
4. Track duplicate jobs, interference, claims by side, resources spent and the next objective made feasible. Compare early assignment, private conditional assignment and late unassigned play in matched or randomized practice scenarios. Vary opponent response speed separately from allied coordination. Do not infer value from a highlight or from selecting only completed drops.

**Evidence that would change the conclusion.** If synchronized views show that the decisive input routinely preceded the first claim, move the proposed cue earlier. If delaying only helps because an ability recovers, classify it as readiness. If reserved players routinely lose the second route before receiving new information, the proposed flexibility was illusory. A failed attempt alone cannot establish indecision.

## Methods and sources

**Checked 16 December 2026.** On EDL select each match and hover each Rejuvenator marker on the live soul differential timeline. Expand 2× and 3× groups by reading each claim time in the tooltip. [games.csv](games.csv) gives the two team rows, match ID, EDL date and availability. [claims.csv](claims.csv) records one three-claim episode per line. Empty side cells denote no recorded share of that episode. Repeated times are distinct entries. The three uncharted games have manifest rows only.

We combined neighboring team groups belonging to one drop. All observed groups total three claims per episode, span at most three displayed seconds and are separated from other episodes in that game by minutes. Side order is taken from the chart. The [earlier extract](../rifts/context.csv) supplies an internal cross-check of each Night Shift 6 group's first timestamp. The chart cannot identify server ticks, private calls, individual decision makers or intentional delay. The records share players and games, so simple counts are preferable to independent-trial significance tests.

### Match locators

| Event | Qualifier | Challenger | Grand final |
|---|---|---|---|
| Night Shift 6 APAC | [9 Dec, two games](https://edl.gg/events/deadlock-night-shift-6-apac/series/qualifier-1-deadlock-night-shift-6-apac-series-1) | [11 Dec, one game](https://edl.gg/events/deadlock-night-shift-6-apac/series/challenger-1-deadlock-night-shift-6-apac-template-challenger) | [11 Dec, two games](https://edl.gg/events/deadlock-night-shift-6-apac/series/grand-final-1-deadlock-night-shift-6-apac-template-grand-final) |
| Night Shift 5 APAC | [2 Dec, three scoreboards only](https://edl.gg/events/deadlock-night-shift-5-apac/series/qualifier-1-deadlock-night-shift-5-apac-series-1) | [4 Dec, one game](https://edl.gg/events/deadlock-night-shift-5-apac/series/challenger-1-deadlock-night-shift-5-apac-template-challenger) | [4 Dec, two games](https://edl.gg/events/deadlock-night-shift-5-apac/series/grand-final-1-deadlock-night-shift-5-apac-template-grand-final) |

**Confidence and conflicts.** Arithmetic is reproducible conditional on the chart transcription. Exact timing bounds depend on the clock model. The two community mechanics pages agree on separate claims but give different soul bounties. The [update history](https://deadlock.wiki/Rejuvenator/Update_history) records timing changes. We excluded bounty amounts and assumed no precise descent or melee duration. Match builds are unverified. Recheck rules after a patch or by 16 January 2027 before live application.

Run [the offline analysis](options.py) and its tests separately here using Python 3 and the standard library. The model uses exact fractions. Its payoffs are independent of the empirical counts.

```sh
python options.py
```

```sh
python -m unittest -v
```
