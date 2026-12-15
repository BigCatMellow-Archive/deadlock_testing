# MOBA strategy research

**Purpose.** Explain how a player changes what both teams can achieve, how an opponent can undo the advantage, and which observations would distinguish competing explanations. Deadlock is the main application. League of Legends and Dota 2 supply comparisons. Coaching, companion features and player assessment are separate uses of the evidence.

## Current result

[How much teamwork can a scoreboard reveal?](credit/README.md) tests a claim against all five games of Deadlock Night Shift 6 APAC and all five games of the 2024 League Worlds final. It includes a [source manifest](credit/sources.csv), [data](credit/players.csv), [event log](credit/events.csv), [reproducible calculation](credit/analyze.py) and [results](credit/results.csv).

The extra player can make an objective safer by changing the opponent's decision to enter. In that situation the valuable contribution can disappear from kill statistics. The study demonstrates a measurement limit and develops a mechanism that could explain it. How often deterrence works in Deadlock remains open.

## Where to look

| Question | Evidence or method | What it cannot settle |
|---|---|---|
| What can the published totals establish? | [Integer optimization and event comparison](credit/README.md#deadlock-results) | Who caused a fight to succeed |
| How do players make a teammate's next move easier? | [Six Faker cases](../moba-coaching/research/MOBA_Game_Theory.md#2-what-faker-does-differently) and [timing](../moba-coaching/research/Coordination.md) | Whether those opportunities can be reliably reproduced |
| How does an opponent respond to pressure? | [Signaling, forced responses and commitment](../moba-coaching/research/Strategic_Models.md) | The probability that a particular opponent chooses the strongest reply |
| How do game rules and skill affect the answer? | [Tactics, rank and patch changes](../moba-coaching/research/MOBA_Tactics_Research.md) | Whether a current mechanic matches a historical match |
| What should be measured next? | [Rift comparison](credit/README.md#the-next-discriminating-observation) and [replay evidence](../moba-coaching/research/Replay_Evidence.md) | Unobserved intentions or unplayed outcomes |

The earlier theory collection stays at its original paths so current links keep working. This directory owns empirical studies, data provenance, findings and the next research question.

## How research proceeds

This project uses the MAPSL [research playbook](https://github.com/BigCatMellow/MAPSL/blob/4d75bd733b24eb65057795c3b14d23fd9b177b04/playbook/RESEARCH.md) and [brief](https://github.com/BigCatMellow/MAPSL/blob/4d75bd733b24eb65057795c3b14d23fd9b177b04/templates/research-brief.md) at the inspected [successor proposal](https://github.com/BigCatMellow/MAPSL/pull/11). The revision is a method reference. Repository authority remains with Deadlock. Use the study itself for its question, evidence, decisions and unresolved issues.

1. **Define a decision.** State what would change if the claim were true. Name the player or team, objective, decision time, information available, alternative and time horizon. For exploratory work, label the comparisons selected after looking at data.
2. **Gather observations.** Define eligibility before selecting successes. Preserve source locators, dates, units, game version if known, inclusion rules and missing fields. Keep public competition records separate from bots, ordinary ranked play and personal sessions. Never fabricate event times from totals. Keep unresolved source conflicts visible.
3. **Choose the appropriate tool.** A scheduling problem may need travel intervals. An opponent who responds to a visible move calls for a strategic model. Joint actions may require overlap counts. Assessing an intervention requires a credible comparison. Identify a missing variable that could reverse the conclusion.
4. **Test the explanation.** Search for a cheap opposing reply, a comparable failure, and a case in which the same outcome arose for a different reason. Recompute from the extract, test assumptions, and obtain independent review for substantive findings. Correct the data or model when it fails and rerun affected results.
5. **State the decision and limits.** Name what was observed, derived, assumed and left open. Link claims to their evidence. Give a recheck trigger for changing facts. Reuse the finding elsewhere only within its evidence limits.

## Evidence and continuation

| Claim or question | Evidence on 15 December 2026 | Confidence and decision |
|---|---|---|
| Higher average credit implies more majority involvement | [D1–D3 bounds](credit/results.csv) allow either ranking. [L3 events](credit/events.csv) give a reversal. | High for the arithmetic under the stated rules. Retire that inference. |
| Co-credit establishes a special partnership | [Faker and Oner in game five](credit/README.md#what-the-faker-example-adds) shared the minimum permitted by their totals. | The count alone is insufficient. Inspect order, cost, timing and alternative helpers. |
| Extra visible cover causes opponents to concede | [Sequential model](credit/README.md#game-theory-changes-what-to-measure) with hypothetical payoffs | Plausible and unmeasured. A hidden route, cross-map race or ignored signal changes the answer. |
| A short-term opening compounds into a team lead | [Feedback model](../moba-coaching/research/Strategic_Models.md#7-feedback) | Open. Trace a specific subsequent change in access, income or response time. A larger gap alone cannot distinguish accumulation from feedback. |

**Next observation.** Begin with the public [OT–Team Focus challenger](https://edl.gg/events/deadlock-night-shift-6-apac/series/challenger-1-deadlock-night-shift-6-apac-template-challenger). Identify every eligible Rift window before evaluating successful plays. The first pass determines whether the footage exposes the information needed to test deterrence. Where only a spectator view exists, preserve uncertainty about what opponents knew. Review [the competing predictions](credit/README.md#the-next-discriminating-observation) before coding. Recheck the source and patch on the next study pass or by 15 January 2027 before using these mechanics in a current-game claim.

**Transfer test.** If timing and visibility can be recovered, compare who could actually arrive before contest closure. Then test similar decisions across opponent response speeds and teammate availability. A true visibility effect should weaken when the opponent cannot see the reinforcement in time. For League or Dota, redefine access, capture and denial under that game's rules. Changes in the ability to respond are comparable even when rewards and assist rules differ.
