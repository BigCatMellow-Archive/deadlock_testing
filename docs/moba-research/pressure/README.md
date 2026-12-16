# When does map pressure force a choice?

**A second threat matters when it takes away an answer the defender could otherwise afford.** Two attacks can look simultaneous and still leave time for one player to handle both. Conversely, a one-second change in a wave can make the same defender choose which loss to accept. This is a testable model of pressure. The match evidence below shows why we need the test.

[Research index](../README.md) · [Rift study](../rifts/README.md) · [Broadcast log](broadcast.csv) · [Reproduce](#reproduce-the-analysis)

## One team, two very different captures

AUSKR captured a Rift and improved its soul differential in both grand final sequences. In game one it took Team Focus's middle Walker. In game two it lost its own. Amber represents AUSKR in these two games and OT in the challenger. Blue represents Team Focus throughout.

| Night Shift 6 APAC | What the spectator view shows | Change in the capturing side's soul differential |
|---|---|---:|
| [Final game 1](https://www.twitch.tv/videos/2955482993?t=02h03m21s) | AUSKR secured the outer Rift at about 20:22. At 20:43 several amber icons were near the blue center. The 20:50 Walker event and the feed crediting Decay show Team Focus lost its middle Walker. | −1,300 at 20:08 to +7,000 at 21:22, a gain of **8,300** |
| [Final game 2](https://www.twitch.tv/videos/2955482993?t=03h24m13s) | AUSKR secured the left Rift at 26:03 with Team Focus at 63%. At 26:13–26:15 a blue icon was near the amber center while several amber icons remained left. At 26:18 AUSKR lost its middle Walker. The feed credits Fono. | −19,300 at 25:47 to −14,200 at 27:01, a gain of **5,100** |

The second sequence is a counterexample to judging map control by a rising soul differential alone. Team Focus lost the local contest and still destroyed a Walker elsewhere. AUSKR narrowed the gap despite losing the structure. The record cannot tell us which alternative either side preferred. A countertrade here means an observed exchange of outcomes, with no assumption of planning or equal value.

The first sequence rules out one tempting explanation. [Rift Troopers are described as advancing in the captured lane](https://deadlock.wiki/index.php?title=Unstable_Rift&oldid=248243). The middle Walker was in a different lane. Under that rule, a direct march of those troopers down their own lane cannot explain the middle loss. An indirect effect through a diverted defender remains possible. So does an independent mid push. Team Focus also recorded a [death at 20:34](../rifts/deaths.csv), between the two events. The footage does not isolate the contribution of the Rift.

**A third path.** In the [challenger](https://www.twitch.tv/videos/2955482993?t=00h42m45s) OT took the left Rift at 12:03 and Team Focus's left Walker at 12:20. At 12:02 blue icons were near OT's right Walker. That Walker survived the interval. The feed credits Fletch with the left Walker, and Team Focus had a death at 12:05. A same-lane follow-up fits the geometry here. Proximity across the map alone cannot establish a credible second threat. We lack a verified time to destruction without intervention.

## How much could a clock alone tell us?

The [original study](../rifts/README.md#reproduce-and-audit) contains five Team Focus wins, with 17 recorded captures and a separate list of Walker losses. For each capture, count the Walkers remaining on each side, then find losses strictly after the marker through the stated horizon. All times below are game clock. The horizons were chosen after inspecting the data.

| Seconds after capture | Enemy Walker lost | Capturing side's Walker lost |
|---:|---:|---:|
| 15 | 0 | 1 |
| 20 | 2 | 1 |
| 25 | 3 | 1 |
| 30 | 5 | 1 |
| 45 | 5 | 1 |
| 60 | 5 | 1 |

These are event counts. No row has multiple losses of the same side in a single window. Four of the 17 captures occurred when **no opposing Walker remained**. Two occurred with no friendly Walker remaining. Among captures with a target still standing, the counts within 30 seconds are **5 of 13** for taking an enemy Walker and **1 of 15** for losing one's own. The lane, wave, health, route and time could narrow eligibility further. Neither fraction estimates the chance of a successful rotation.

| Game | Rift and side | Walker event within 30 seconds after | What we can classify |
|---|---|---|---|
| Q1 | 12:02 GS | TF 12:30 (+28) | Lane unknown |
| Q1 | 27:32 TF | GS 27:57 (+25) | Lane unknown |
| Q2 | 19:52 GS | TF 20:09 (+17) | GS had already lost one at 19:41. Lane unknown |
| C | 12:03 OT | TF 12:20 (+17) | Same lane |
| F1 | 20:22 AUSKR | TF 20:50 (+28) | Different lane |
| F2 | 26:03 AUSKR | AUSKR 26:18 (+15) | Opponent took middle |

**A bound from partial observation.** Counting all five enemy losses as same-lane follow-ups would mislabel at least one. Of the five, between **one and four** can be same-lane events given the three unresolved qualifier lanes. Even the one verified alignment does not establish that the Rift caused the loss. No defensible lower bound above zero follows for the number caused by the capture.

**Direction matters.** In the preceding 30 seconds, one enemy Walker and one friendly Walker fell across the sample. In Q1 Team Focus took a Walker 15 seconds *before* its 19:35 Rift. In Q2 the capturing team lost a Walker 11 seconds *before* the marker. A symmetric search would merge preparation, follow-up and counterplay. The earlier period is also a poor untreated comparison because teams can react before a capture.

**What else can distort the comparison?** In [the two windows without a recorded death](../rifts/README.md#what-a-death-free-interval-hides), Team Focus at 26:04 in C had no enemy Walker left to take. AUSKR at 20:28 in F2 still faced three. Matching on recent deaths alone compares different opportunity sets. A coach or analyst should preserve the alternatives that existed at the time before drawing conclusions from different results.

## The defender's scheduling problem

**Proposed mechanism.** Freeze the decision before a player leaves. For each threatened location, estimate the last time an adequate defense could finish. An adequate defense could be clearing the wave, delaying the last hit until help arrives or maintaining contest for a specified duration. Reaching a map coordinate is insufficient. Include detection, communication, respawn, travel, execution and any recovery needed before the next action.

For simultaneous jobs that each require one distinct player, connect a job to every defender who can complete it in time. [Hall's theorem, §1.1.1, Theorem 1.5](https://math.mit.edu/~goemans/18453S17/matching-notes.pdf#page=6) says a complete assignment exists exactly when every subset of jobs has at least as many distinct eligible defenders as jobs. Two jobs with only the same eligible player fail even with five others alive. This theorem applies to the simplified assignment. If one player can do both in sequence, that restriction can invent a shortage.

### A one-second change

All numbers here are **hypothetical**, in seconds from the same decision. The jobs and timing were not inferred from the broadcasts. Both jobs are available immediately. A defender arriving exactly early enough to finish by the deadline succeeds.

| Job | A first arrival | B first arrival | Work time | Finish by | Loss if conceded |
|---|---:|---:|---:|---:|---:|
| Clear side wave S | 2 | 6 | 2 | 5 | 5 units |
| Stop middle push M | 3 | 8 | 1 | 8 initially | 8 units |

Travel between jobs takes three seconds either way. All other defenders are unavailable in this example. A can save side at second 4, transfer and finish middle at second 8. Sending A to middle first finishes it at 4 but leaves side until 9. B alone cannot meet either deadline.

| Change from the stated setup | Cheapest adequate response | Unavoidable loss in this model |
|---|---|---:|
| Original deadlines | A handles side then middle | 0 |
| An attacker advances the middle deadline to 7 | A saves middle and gives up side | 5 |
| Same advance, B can arrive middle at 6 | A saves side and B saves middle | 0 |
| Same advance, transfer takes 2 | A handles both again | 0 |

**Where does the gain appear?** A player who speeds up the middle push can create a gain in the *side* lane even if middle survives. The defender now spends the scarce player where the loss would be greater. Counting only the structure in front of the attacker would miss the contribution. A faster backup or a shorter transfer route eliminates it. This is one way an individual action could change a teammate's opportunity without either player being present at the other's objective.

For a middle deadline D of at least 4, backup arrival b and transfer time t, both jobs are feasible exactly when **min(5 + t, b + 1) ≤ D**. A must handle side. Either A then completes middle or B does. This is independently checked against enumeration over 378 input combinations. With D = 7 and t = 3, a plausible b from 6 to 8 spans opposite conclusions. Record the forced loss as uncertain. If D is already known, measuring B’s arrival would resolve this uncertainty.

## From a scheduling conflict to a strategic decision

A conflict establishes that something must give under the stated constraints. It says nothing yet about whether creating it pays. [Sequential games and commitment](https://oyc.yale.edu/economics/econ-159/lecture-14) motivate solving the defender's best reply before valuing the attack when that commitment is observable. Hidden or reversible commitments require a different information model.

Assume the attacker's effort to advance middle costs 2 units. Use a local zero-sum approximation in which every unit lost by the defender transfers to the attacker, and no other payoff changes. With an ordinary transfer and late backup the net gain is 5 − 2 = 3. With a fast answer it is −2. If the attacker assigns probability q to the first case and chooses before learning which holds, the expected gain is **5q − 2**. The decision changes at **q = 0.4**. No frequency in the match data estimates q.

Three challenges change the answer.

- **A third reply.** If the defender can concede side and gain 4 elsewhere, the effective loss in the conflict case falls to 1. If that trade is the best reply and leaves middle safe, the attacker loses 1 net even though the two local defenses cannot both succeed. The solver covers the two local jobs only.
- **A cheap delay.** If a single ability buys one more second in middle at negligible cost, A can again handle both. If using it prevents a later contest, charge that cost too. Treat the deadline as a consequence of actions where appropriate.
- **Information.** A defender who learns of the side threat too late may lose it despite a feasible route. Code surprise or late execution separately from physical impossibility. If the attacker cannot observe the backup in time, choosing well can still lead to a bad outcome.

**How this could compound.** A saved second changes the assignment. Losing a structure might then force a longer safe route on the next cycle. To claim feedback, show the next feasible assignment actually changed because of that loss. Measure the next route and arrival slack again with the structure plausibly intact. Repeated captures or a growing lead alone leave the mechanism open.

## How the same idea applies to Faker

Two [cases from the earlier Faker research](../../moba-coaching/research/MOBA_Game_Theory.md#2-what-faker-does-differently) change the available replies in opposite directions.

**Adding a reply for an ally.** Asked why he repeatedly chose Galio against RNG in 2017, [Faker cited mobility and his teammates' comfort](https://www.invenglobal.com/articles/3341/skt-t1-faker-i-hope-to-finish-the-final-series-within-3-games-so-i-can-go-eat-quickly). In the example above, moving B's arrival from 8 to 6 restores a feasible assignment. A teammate can stay on side because someone else can now cover middle. The interview supports the rationale. It does not tell us how many attacks were deterred. In Deadlock, compare an exposed wave with and without a viable helper route. The relevant time ends when the ally loses the ability to survive, which may be earlier than the Walker deadline.

**Removing a reply for an opponent.** In 2024 [Oner credited Faker with inducing the opposing mid-laner to spend Flash and calling for the follow-up](https://www.invenglobal.com/articles/18773/t1-keria-on-reaching-4000-assists-it-was-possible-because-i-played-alongside-great-players). One player removed an escape and passed the information to a teammate who could act. In a Deadlock comparison, mark when an escape becomes unavailable, when the teammate learns it, the earliest effective follow-up and the earliest substitute defense. If the target reaches cover first, the spent escape may still buy lane space, but the immediate takedown opportunity has expired.

The two interviews describe actual choices. The timing model is our interpretation. It suggests a way to evaluate a contribution even when individual statistics are silent. Identify the specific response that became possible or impossible and whose next decision changed. An unchanged response set weakens this explanation, even if the team later wins.

## Transfer and falsification

| Source and status | Result relevant here | What to test in Deadlock |
|---|---|---|
| [Drachen et al., Dota 2, p. 2](https://andersdrachen.com/wp-content/uploads/2014/07/ieee-gem2014_submission_72.pdf#page=2), empirical study | In 196 games across four tiers, professional teams tended to change zones more often while staying closer together than amateur teams. | Measure whether tighter spacing preserves a second route or simply leaves another lane uncovered. Distance alone cannot identify coordination. |
| [Gao et al., professional League of Legends, abstract and conclusion](https://arxiv.org/abs/2610.33626), preprint | In 2025 MSI and Worlds, trailing teams more often left major objective areas empty. The fitted model reproduced only part of the difference. | Compare similar prior economies, routes and wave states before attributing non-entry to a visible threat. These observational estimates do not transfer as Deadlock probabilities. |
| [Deadlock Walker mechanics](https://deadlock.wiki/Walker), community reference, sections on defense and backdoor protection | Lane progress and defensive conditions matter for damaging a Walker. | Verify the patch, wave and target state before using a projected loss as a deadline. A player appearing near a Walker may create no urgent obligation. |

**Distinguishing skill effects.** Faster enemies can shorten their transfer time. Faster allies can also advance a deadline. These move the same inequality in opposite directions. Estimate both within comparable states before predicting how a tactic scales with rank. The five wins here offer no estimate of a rank effect.

**Next discriminating evidence.** For F2, identify Fono's first commitment to center and the last moment an AUSKR player could leave the left side and still save middle. If the middle loss was already unavoidable before the Rift drew any additional player, the claim that this rotation exposed middle weakens. If one teammate could have covered both after a cheap delay, the claim of a forced sacrifice fails. A player viewpoint or synchronized replay is needed for information timing.

For a new sample, include uneventful and defended attacks. At the decision freeze, record the two jobs, no-response deadlines with uncertainty, eligible players, both travel orders, minimum work times, visibility and best outside trade. Before revealing outcomes, have a second reviewer independently label the assignment feasible, impossible or unresolved. Compare prediction disagreements to actual actions and the next opportunity. A demonstrated successful defense falsifies an impossibility claim under the same conditions. A failed defense cannot prove one.

## Reproduce the analysis

**Sources checked 15 December 2026.** [Match IDs and EDL game links](../rifts/README.md#reproduce-and-audit), [Rift markers and leads](../rifts/windows.csv), [structure row clocks](../rifts/context.csv), [three targeted broadcast observations](broadcast.csv) and [event report](https://edl.gg/news/dlns-6-apac). Recheck rules by 15 January 2027 or after a patch before applying to live play. The tournament build is unverified.

- The join assumes three Walkers per side, one loss per structure and complete chart markers. It interprets the structure row as the losing side, checked against the three available post-capture cases in the challenger and finals. Qualifier classifications retain that assumption. The marker is the time anchor. The spectator overlay can lag. One second can change inclusion at the 15-second boundary.
- The broadcast log samples all resulting post-capture pairs in C, F1 and F2 within 30 seconds. Playback locators use the [Twitch archive](https://www.twitch.tv/videos/2955482993). Left and right refer to the displayed minimap, blue at top. The event feed and disappearance of the corresponding Walker marker identify the lost lane. The F1 outer side appears right, but only outer versus center enters the analysis. No unseen route or intention is assigned.
- TF denotes Team Focus and GS denotes Glorp Stone. Raw lead readings are TF-positive. The script orients them to the capturing team and subtracts the reading near −15 from the one near +60. The displayed precision mixes rounded thousands and exact values. Differences are approximate. The three cases include other income and deaths.
- Confidence is high in the arithmetic conditional on the extract, moderate in the visual lane classifications, and unresolved for compelled movement or economic causation. A single tournament path cannot establish population rates. The scheduling model is a separate hypothetical exercise.

Run [pressure.py](pressure.py) and [the tests](test_pressure.py) separately from this folder with Python 3 and the standard library. The model permits idling and enumerates both orders without double assignment. It assumes fixed work and travel times, one sufficient defender per job, no interruption and additive losses. It cannot simulate the match.

```sh
python pressure.py
```

```sh
python -m unittest -v
```
