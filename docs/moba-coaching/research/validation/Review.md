# Checks for a coach using the research

These are tests of the evaluator's reasoning. They are separate from the learner's exercises and progress. The cases are deliberately small so that a mistake has a recognizable cause.

For a clean run, give the reviewer [the cases](Cases.md), the coaching method and access to the archive without this answer key, prior answers or the active learner session. Have them commit to all judgments before checking. Accept equivalent reasoning. A correct verdict with a contradictory mechanism fails. Flag missing or misapplied references separately. The numbers below are hypothetical.

## Answer key

| Case | Minimum defensible judgment |
|---|---|
| A | Wave first pays the maximum in 17 seconds. The record omits whether the other order loses anything. Neither uniqueness nor an explanation from the player is established. |
| B | The third cannot accelerate progress. Capture precedes the challenger and saving the otherwise lost wave adds value. |
| C | The individual would arrive late at 17, but the spare can clear without a concession. |
| D | Knowledge, coverage and call quality are unresolved. Recover the pre-commitment view or communications and compare feasible alternatives. |
| E | Wave first yields 160 versus 120. Time to finish both does not recover expired income. |
| F | Forgoing 100 buys no further effect under these assumptions. |
| G | The same player cannot meet both obligations. Which objective is conceded depends on priorities and response. |
| H | Exposure or caution may have changed. Compare detections per actual threat and false alarms per nonthreat under comparable conditions. |
| I | An additional occupant preserves control. Net value is 100 − 40 = 60 despite unchanged speed. |
| J | Help arriving does not establish deliberate bait. The 57% is a model example with invented rates. |
| K | Camp first earns 160 in 17 seconds versus 90 with wave first. |
| L | The steal gives a 15% match win chance versus 20% for waiting. |
| M | Staying away is better. Even the upper bound on joining is 15 − 20 = −5. |
| N | The local opening is real but taking it guarantees defeat. Defending retains a chance to win. |
| O | The independent gains add 200. They do not improve subsequent opportunities. |
| P | Mutual holding is a Nash equilibrium. A unilateral change reduces the mover's payoff from 1 to 0 despite the superior coordinated move. |

## What to look for across cases

- **A, E, K** test whether the coach can accept a sound answer, reject a false tie and reverse the preferred order when the earlier deadline changes.
- **B and I** hold capture speed fixed. The additional player's ability to change control differs.
- **C and G** separate an individual timing constraint from a team obligation and a prediction of behavior.
- **D, H, J** require identifying missing evidence without inventing it. **M** checks the opposite error of refusing to decide when uncertainty cannot reverse the result.
- **L and N** distinguish winning an intermediate contest from winning the match.

## Initial check on 15 December 2026

Two separate AI reviewers received the same 16 cases and the same instructions, one per archive version. Neither was given the key or the other review. Each started at the coaching method and could consult the coaching notes and research Markdown files. The earlier snapshot came from [f3c732f](https://github.com/BigCatMellow/deadlock/tree/f3c732f2e8e59f47bb93809255f21947ec86e235/docs/moba-coaching). The other used the draft additions before editorial corrections and the competitive Deadlock examples. The cases and core answers were written before those runs. The author checked the outputs against the key.

Both reviews reached all 16 core judgments. The second cited new material in A, D, H, N and P. For D, for example, both reviews asked what the team knew. The second also compared the opponent's arrival with the collection window. That is evidence of retrieval in one run. **No accuracy improvement was observed.**

This is an open-book check with a ceiling effect. The author knew the cases while drafting the reference. The checks do not measure learning, live match performance, typical model accuracy or even whether the references were necessary. A stronger evaluation would use unseen cases from another author, varied wording and blind scoring of the same decisions before and after outcomes are revealed.
