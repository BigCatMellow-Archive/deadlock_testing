# Did they take the bait?

**A team can recognize a trap and still be right to enter.** The alternative might cost more. To explain a successful play, separate what the opponent learned from what the opponent could afford to do.

Consider a Deadlock team damaging Midboss. If the defenders stay away, the attackers can finish. If the defenders enter, the attackers can turn and fight. Both moves can be part of one plan. Asking whether the attackers *really* wanted the objective or the fight can erase the most important part of that plan, the condition for switching.

[Research index](../README.md) · [Competitive accounts](#what-the-players-said) · [Deadlock data](#how-much-could-a-scout-infer) · [Reproduction](#methods-and-sources)

## What the players said

These League of Legends cases were selected for contrasting explanations. They supply player or coach testimony and public results, with no estimate of how often each mechanism occurs.

| Case | Evidence | What follows |
|---|---|---|
| A genuine weakness | [Xmithie on Immortals against TSM](https://www.invenglobal.com/articles/11652/imt-xmithie-ive-won-my-last-3-games-against-doublelifti-might-be-his-curse) described playing Graves without Flash, an escape option. He wanted TSM to attack him so allies could respond. [Immortals won](https://gol.gg/tournament/tournament-matchlist/LCS%20Summer%202020/). | He reported deliberately inviting the attack. TSM could have correctly identified the missing escape. Its estimate of his survival time remains unknown. |
| A valuable objective | [Kiin on Afreeca against SANDBOX](https://www.invenglobal.com/articles/7627/af-aiming-for-kaisa-the-item-build-that-can-evolve-q-early-is-best-the-ruined-king-build-should-be-done-with-vayne) confirmed using Baron to draw a final fight the team liked. [Game three](https://gol.gg/game/stats/15597/page-game/) also records a Baron for Afreeca. | The testimony establishes the lure. A Baron total cannot locate that attempt or reveal whether the opponent misjudged it. |
| A rejected invitation | [Griffin coach cvMax](https://www.invenglobal.com/articles/4861/a-new-challenger-enters-the-lck-griffin-lehends-i-really-want-to-take-a-game-off-of-kingzone-dragonx) described preparing a counter to Kai’Sa and repeatedly trying to induce MVP to select her. MVP declined. Griffin won the series. | The intended response failed to occur. Using the series result to grade the lure would reverse the finding. |

### Faker and the second exposure

In the 2016 Worlds semifinal, [published team communications](https://www.invenglobal.com/articles/5387/an-exploration-of-meta-adaptation-revisiting-miss-fortune-and-leona) show Faker initially interpreting ROX's Miss Fortune selection as a mistake. Wolf entertained the possibility that it was intentional. [After the series](https://www.invenglobal.com/articles/188/postmatch-team-interview-with-all-of-skt-t1), Faker explained that SKT left the pick available again because the team thought its bottom lane could handle it. Wolf described prior experience with the pick and a misjudgment about the matchup. SKT then banned it from game four. [ROX won games two and three](https://gol.gg/game/stats/4693/page-summary/).

The second loss is the useful comparison. SKT already knew the unusual support was deliberate. The estimate still at issue was **how well their own response would work**. A viewer who labels both losses “surprise” misses the change in the decision. The eventual ban also consumed a ban that could have addressed something else. The series does not isolate the effect of the ban, establish exceptional updating speed or show that ROX intended to fool Faker.

A comparable Deadlock question after the first successful counterattack is whether the other team recognized the waiting player, whether it expected to survive until help arrived, and which alternative route it gave up. Those are three different pieces of evidence.

## When the opponent is right to enter

**Original model.** At the last safe moment to approach, let p be the defender's probability that the attackers already have cover in position to punish entry. Use a common horizon through the next objective opportunity. Assume losses in arbitrary team utility units, including the cost of leaving a lane. Smaller is better.

| Defender action | Cover absent | Cover ready |
|---|---:|---:|
| Enter now | 1 | 9 |
| Concede and trade elsewhere | 5 | 5 |

Expected loss from entering is 1 + 8p. Below 50% the defender should enter under these assumptions. At 40%, entering costs 4.2 in expectation. When cover actually appears, a loss of 9 is compatible with a good decision. Even perfect footage of that one loss cannot establish whether 40% was well calibrated.

**A third reply changes the game.** Suppose a safe check tells the defender the state before either option expires. Acting optimally after the check costs 1 without cover and 5 with cover. At 40%, that averages 2.6. The check is worth at most 1.6 units of time, exposure and other costs. If checking makes entry impossible, the defender can only concede after checking. The information then has zero value for the remaining choice. The delay itself costs 0.8 units before any direct cost of checking, because conceding costs 5 against 4.2 for immediate entry. If the check alerts the attackers and they can reposition, the fixed-state calculation no longer applies.

### What the attacker controls

In a [signaling game](https://ocw.mit.edu/courses/14.126-game-theory-spring-2024/mit14_126_s24_lecture_3_signaling.pdf), the observer must account for which informed actors would choose the visible action. Let C denote ready cover and S a visible invitation. The posterior odds equal the prior odds times P(S given C) / P(S given no C). These probabilities depend on both teams' strategies.

Suppose prior cover probability is 20%. If covered teams invite entry 60% of the time and uncovered teams do so 20% of the time, the invitation triples the odds. The posterior is 3/7. Under the table above, entry still wins. If a teammate repeats exactly that observation and the team counts it as independent evidence, it gets 9/13 and concedes. A second report can coordinate action without supplying a second observation. Independent sight of another player could genuinely change the estimate.

If covered teams start showing the invitation every time and uncovered teams stay at 20%, the posterior becomes 5/9. Now the response reverses. That can make the signal useful for securing an uncontested objective yet worse for starting a fight. If both types always show it, it reveals nothing about cover, though the objective can still demand action. These are conditional responses to assumed behavior. An equilibrium claim would also require payoffs and incentives for both attacker types to keep those policies. See the [earlier bluffing model](../../moba-coaching/research/Strategic_Models.md#1-bluffing).

### How an individual creates a team advantage

The community [Midboss description](https://deadlock.wiki/Midboss) documents a roar audible to both teams as health falls. It can announce progress without disclosing the location of every attacker. The [minimap rules](https://deadlock.wiki/Minimap) describe ways a player can reveal themselves, including shooting a structure, alongside exceptions. Verify both on the relevant build.

One attacker can stay off the enemy map near an approach. The team pays for that position in lost damage or lane income. If a defender checks the approach, a teammate may finish before the defender can contest. If the defender rushes, the waiting player may interrupt entry. If the defender trades for a Walker, the attackers may have paid for cover that changed nothing. A visible sixth player elsewhere can also help the defenders eliminate one possible source of cover, provided the travel time rules out returning.

To establish compounding, follow the next move. Did the delay allow an additional [crystal claim](../options/README.md#how-much-time-was-actually-available)? Did the resulting advantage let someone reach a [second threatened lane](../pressure/README.md#the-defenders-scheduling-problem) before the opponent could reset? Subtract the lost lane opportunity and check whether the same player could have arrived anyway. A fight win followed by a larger lead leaves both links unresolved.

## How much could a scout infer?

**Observed Deadlock data, simulated information.** A narrower question is answerable without knowing anyone's intent. Give a forecaster the six active player names and six heroes for a team. Hide who played each hero. How informative are earlier assignments? We reconstructed 132 pairings from all 11 games of Night Shift 5 and 6 APAC. This exercise assumes both complete sets are known. It makes no claim that a live drafter saw those sets before assignments were revealed.

Of the 132 assignments, 77 were the first appearance of that hero for that team in this sample. Once, the last player was absent under the displayed name. In the remaining **54**, the last player kept the hero **40 times** and another player took it **14 times**. A rule that predicts only the previous player therefore covers just 54 of 132 cases.

### Four changes were inevitable

In [game one of the Night Shift 6 final](https://edl.gg/events/deadlock-night-shift-6-apac/series/grand-final-1-deadlock-night-shift-6-apac-template-grand-final?match=match-1), every Team Focus hero had a prior assignment and all six prior assignments pointed to active players. The predictions still could not all be true.

| Hero | Most recent Team Focus player | Actual player |
|---|---|---|
| Holliday | 951 | 951 |
| Paige | Egg Man | Egg Man |
| Lash | FONO | SUNDAYY |
| Venator | FONO | Just |
| Mirage | SUNDAYY | Cfk1234 |
| Pocket | SUNDAYY | FONO |

FONO could keep at most one of Lash and Venator. SUNDAYY could keep at most one of Mirage and Pocket. At least two changes were certain given this history and lineup. All four changed.

Two further pairs occur in the [extract](assignments.csv). For Glorp Stone in 148439288, Billy and Viscous both pointed to DiscoVirtuoso. For AUSKR in 152343093, Lash and Shiv both pointed to Decay. Across all games the lower bound is **four of the fourteen**. For each player with k predictions in a game, at least k − 1 must fail. This says how many must change given each observed history. It neither identifies which heroes must move nor explains why the team chose that lineup. Treating the other ten as deliberate misdirection would also be unjustified.

### Can a different hero tell us who plays this one?

We compared three forecasts. Uniform gives each player one chance in six. Separate uses the team's earlier count for each hero and active player plus one, normalized across the six players. Joint gives each of the 720 possible one-to-one assignments weight equal to the product of those six smoothed counts. Sum the normalized weights of assignments containing each pairing to get its probability.

| Evaluation set | Hero assignments | Uniform loss | Separate loss | Joint loss |
|---|---:|---:|---:|---:|
| All games | 132 | 0.83333 | 0.76532 | 0.74563 |
| After each team's first game | 108 | 0.83333 | 0.75021 | 0.72614 |
| First appearance of hero for team | 77 | 0.83333 | 0.83333 | 0.82427 |
| Same player as last time | 40 | 0.83333 | 0.58257 | 0.53952 |
| Different player with previous player present | 14 | 0.83333 | 0.90854 | 0.90229 |

Rows overlap. Lower mean Brier loss is better. The last two rows are defined using the answer and cannot be selected in advance. A model that relies on repetition should be expected to struggle on the switch subset.

**A gain and a failure, selected after scoring.** In [the next game](https://edl.gg/events/deadlock-night-shift-6-apac/series/grand-final-1-deadlock-night-shift-6-apac-template-grand-final?match=match-2) Team Focus had no earlier Infernus in the sample. The other five heroes each had a history with a different active player. That raised the probability of FONO on Infernus from 16.67% to 23.70%. FONO played it. In the first game, the same reasoning lowered the probability of SUNDAYY on Lash from 22.22% to 14.89%. SUNDAYY played Lash. A constraint can make a useful inference possible and amplify a mistaken assumption about someone else.

**How this changes a map read.** Suppose the only missing enemy who can interrupt a claim is also the only one who could save a Walker. Assume all other enemies are ruled out for both jobs. The team estimates a 60% chance of each intervention by its deadline. If neither order of travel permits both interventions, those estimates cannot describe the same game state. Their sum must be at most 100%. Even without deciding which estimate to reduce, the attacking team knows that at least one deadline will go unanswered if it can create both threats at once. A substitute defender, an ability that covers both areas, or enough time for a return trip defeats that conclusion.

The transferable idea is **to check whether several plausible forecasts can all happen together**. In a fight this requires travel times, range and ability availability. One hero may cover two jobs in sequence. Applying a rigid one-to-one rule to those jobs without checking overlap would repeat the error in reverse.

## What would demonstrate deception?

A [2024 review of deceptive movements in sport](https://link.springer.com/article/10.1186/s40798-024-00730-8) distinguishes intentionally supplying misleading information from intentionally concealing an outcome. We borrow its distinction and intent requirement. Its findings on physical movement cannot establish an expertise effect in Deadlock.

| Question | Evidence needed | Rival explanation |
|---|---|---|
| Was the cue deliberately offered to draw a response? | A pre-play call, planned variation or corroborated account | The action was valuable even without a response |
| Did it change what the opponent believed? | A timed prediction or call before and after the cue, with the opponent's view | The opponent understood the danger and entered because concession cost more |
| Did that belief change the action? | A still-feasible alternative and a comparison where the cue changes | The team had committed earlier or had no other route |
| Was it worth doing? | Opponent response, team payoff through the next decision and a comparable alternative | The same result was available with less exposure |

**Proposed test.** Sample objective approaches from first damage, including abandoned attempts, before looking for fights or [completed drops](../options/README.md). Freeze the defender's view immediately before and after a specified cue. In matched scenario variants, randomly show different observers the original view or a version with the candidate cue withheld. Record a probability that a second attacker is already inside a marked approach zone, then the preferred response and its deadline. Score the location from synchronized full views. Obtain sender plans separately. A change in observer forecasts alone says nothing about the sender's intent.

To separate recognition from execution, compare the same clips with extra viewing time and with the original deadline across experience groups. Then test novel positions with actual travel and allied coordination required. Better forecasts without better timely actions would shift attention toward execution or team agreement. If only extra time helps, investigate attention costs. If improved forecasts transfer to new teams but the decisions do not, recheck payoffs and teammate reliability before attributing the gap to rank. These are hypotheses. This dataset contains no rank comparison.

## Methods and sources

Checked 16 December 2026. Use the [six EDL series links](../options/README.md#match-locators) and [match manifest](../options/games.csv). For each game, pair the displayed player and hero on each scoreboard row. The manifest's missing status concerns event charts only. All 11 scoreboards were readable. TF denotes Team Focus and GS denotes Glorp Stone. OT and AUSKR retain their short labels. Names are matched literally within each team. Substitutions and aliases can look alike. Night Shift 6 names and teams agree with the [earlier series rosters](../credit/players.csv). That cross-check cannot detect a swapped hero. Row order carries no drafting information.

[Analysis](signals.py) processes the games by date, stage and game number. Only earlier games in these two events enter each team's history. The two current sets are sorted separately. The score per hero sums squared errors over the six candidate probabilities against a one-hot outcome, then averages across heroes, using the loss orientation of [Gneiting and Raftery, section 3, example 1](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf). It evaluates individual probabilities, leaving accuracy of the entire six-player assignment open.

Joint loss was lower at equal smoothing values of 0.25, 0.5, 1, 2 and 4. Smoothing itself matters. Separate at 0.25 scored 0.70002, better than joint at 1. The comparison is exploratory. Four teams recur, and players and outcomes are dependent. A fresh event with choices fixed in advance would test generalization. Recheck names against stable IDs and verify tournament visibility rules before attempting a live scouting claim. Recheck the [Midboss changes](https://deadlock.wiki/Midboss/Update_history) and map rules after patches or by 16 January 2027. Exact tournament builds remain unknown.

Run from this directory with Python 3.8 or newer and the standard library. The [tests](test_signals.py) check coverage, order, masking, probabilities, collisions and reported results.

```sh
python signals.py
```

```sh
python -m unittest -v
```
