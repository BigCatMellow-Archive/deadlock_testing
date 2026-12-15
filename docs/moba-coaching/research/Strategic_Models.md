# Strategic models for MOBA analysis

**Status** — Original derivations and counterexamples for the coaching knowledge base. Each model isolates a causal claim. The underlying tools come from the linked literature. All numbers are constructed, all probabilities are conditional on stated assumptions, and none are estimates of Deadlock player behavior. These models have no standing as a player rating system.

| Claim to investigate | Model | Result under the stated assumptions |
|---|---|---|
| A visible advance means backup is coming. | [1. Bluffing](#1-bluffing) | Even rational players can sometimes advance alone. A stationary likelihood estimate may fail after the opponent adapts. |
| Drawing two defenders creates an advantage. | [2. Forced responses](#2-forced-responses) | Only the opponent's cheapest adequate answer establishes the minimum burden of a threat. |
| More players should secure the objective. | [3. Marginal contribution](#3-marginal-contribution) | Reinforcement can be redundant, essential or harmful, even at the same headcount. |
| Better mechanics matter independently of strategy. | [4. Execution thresholds](#4-execution-thresholds) | A modest execution improvement can unlock a new strategy and change the defender's incentives before the move occurs. |
| The player who finished the kill contributed the most. | [5. Joint value](#5-joint-value) | Different counterfactuals assign different credit to the same play. |
| Free information is always useful. | [6. Information and commitment](#6-information-and-commitment) | Private, optional information has a nonnegative decision value. Gathering or publicly revealing it can change the game. |
| Winning a small advantage makes the next one easier. | [7. Feedback](#7-feedback) | Compounding requires a specific link back to future production, and can reverse under adaptation. |

## 1. Bluffing

**Question.** What determines how reliable an enemy's aggressive movement should be when both players know that the movement conveys information?

A defender at a crossing privately knows whether a teammate is close. The defender can stay back, giving both sides zero, or step forward. After a step, the opposing player can yield or challenge. The defender has backup with probability 1/4. The responder sees the step but cannot see backup. Payoffs below are to the advancing defender. The other side receives their negative.

| Defender's private state | Opponent yields | Opponent challenges |
|---|---:|---:|
| Has backup | +2 | +4 |
| Alone | +2 | −2 |

A backed defender always steps. If an isolated defender never steps, the responder would infer certain backup from a step and yield. That gives the isolated defender a reason to bluff. If both types always step, the responder expects the defender to earn 4 × 1/4 − 2 × 3/4 = −0.5 from a challenge. Challenging then beats yielding for the responder, so the isolated defender prefers staying back.

**A partially revealing equilibrium.** Let *p* denote the probability of backup after a step. The responder is indifferent when **4p − 2(1 − p) = 2**, or **p = 2/3**. Let *b* be the probability an isolated defender steps. Bayes' rule gives **p = 1/(1 + 3b)**. Thus **b = 1/6**. If the responder challenges with probability *c*, the isolated defender earns **2(1 − c) − 2c** from a step and zero from staying. Indifference requires **c = 1/2**.

The equilibrium therefore has all backed defenders advancing, isolated defenders advancing one time in six, and the responder challenging half the advances. One third of observed advances are bluffs, although an isolated defender bluffs only one sixth of the time. The denominators differ.

**Stress test.** Introduce a third option for the responder, retreating to cover without yielding the whole resource. If it gives the defender only +1 regardless of backup, it beats both original replies for the responder at the old posterior. The calculation no longer describes an equilibrium. A new piece of cover can invalidate a sophisticated read without changing either player's intelligence.

**Solving the revised game.** Full yield is now worse than cover in both states. The responder is indifferent between challenging and cover when **4p − 2(1 − p) = 1**, so **p = 1/2**. That requires **b = 1/3**. An isolated defender earns zero when **1(1 − c) − 2c = 0**, so **c = 1/3**. Backed defenders still advance, and the responder takes cover on the other two thirds of advances.

| Equilibrium quantity | Yield or challenge | Cover also available |
|---|---:|---:|
| Chance an isolated defender bluffs | 1/6 | 1/3 |
| Chance of backup given an advance | 2/3 | 1/2 |
| Chance the responder challenges an advance | 1/2 | 1/3 |
| Expected responder loss per initial encounter, including no advance | 3/4 | 1/2 |

**The counterintuitive result.** Safer defense doubles the rate of bluffing by isolated opponents while reducing the responder's expected loss by one third. It changes both the cost of a successful bluff and the frequency with which bluffs are challenged. A metric counting how often an opponent steps forward would suggest the safer position is worse. It would be measuring the wrong outcome. This is an existence result under these payoffs, not a general law that cover increases bluffing.

**Deadlock meaning.** A low-health defender walking toward a wave is a cue, not a reliable declaration of support. Cover can offer a lower-cost test. The model omits visible ability use, learning across waves, hero asymmetry and allies acting independently. Its informative result is how behavior, beliefs and available replies jointly determine the signal. [MIT, signaling games](https://ocw.mit.edu/courses/14.126-game-theory-spring-2024/mit14_126_s24_lecture_3_signaling.pdf)

## 2. Forced responses

**Question.** When does an individual threat actually force a collective concession?

A side-lane attack creates three possible costs to the opposing team, all measured on one hypothetical scale relative to the world without the attack.

| Opposing plan | Cost |
|---|---:|
| Ignore and lose the structure | 8 |
| Send a spare defender who can clear | 1 |
| Withdraw the principal initiator from the main fight | 6 |

If the opponent can observe the attack and choose freely, the minimum cost is **1**. A plan spending 3 units to cause this costs more than it forces under a zero-sum local approximation. Seeing the opponent spend 6 in one match shows what that opponent chose, not what the plan compelled.

Now a teammate cuts off the spare defender's safe clear. Suppose the cheapest remaining replies cost 8 and 6. The pressure now forces at least **6**. If the added teammate sacrifices 2 elsewhere, the combined plan costs **5** and produces a guaranteed net **+1** in this model. The change arose because a cheap response disappeared.

**Second-order counter.** Let the enemy have a fourth reply that costs 0.5, finishing the other side's base before the side attack matters. The guarantee vanishes. In a terminal race, a linear resource scale may be inappropriate altogether. A successful finish overrides any later structure value.

**Interpretive boundary.** This is sequential best response with a visible commitment. In a simultaneous game neither side observes the other’s current choice before acting. Depending on payoffs, an equilibrium may use pure or mixed strategies. In a non-zero-sum local exchange, harm to the opponent is not automatically helpful to the initiator. Independent benefits, such as collecting an otherwise lost wave, must also enter the comparison. [Yale, backward induction and credibility](https://oyc.yale.edu/economics/econ-159)

## 3. Marginal contribution

**Question.** Should a second player occupy an objective, hold an approach or remain elsewhere?

Let the total value difference between winning and losing the contest be *V*. Moving one player changes the chance of winning from *p₀* to *p₁*, creates an expected additional cost *C* elsewhere and changes other expected payoffs by *D*. With a common baseline and no double counting, the incremental value is **(p₁ − p₀)V + D − C**.

Suppose *V* = 10, *C* = 2 and *D* = 0. Raising success from 90% to 99% gains 0.9 and costs 2. Raising it from 45% to 75% gains 3 and costs 2. A large prize alone cannot establish the value of another arrival.

**The [Rift](https://deadlock.wiki/Unstable_Rift) distinction.** A second occupant contributes no extra capture speed under the documented rule. That does not imply zero change in success probability. They can preserve presence through a displacement, defend the primary occupant or close an entry. A covering position outside the circle may protect the occupant without the same forced reveal. The choice set includes more than “join or farm.”

**Uncertainty bound.** If the plausible improvement is between 5 and 15 percentage points, even the optimistic gain of 1.5 is below the cost of 2. If it is between 10 and 35 points, the preferred move changes within the range. The most useful missing fact is then one that narrows that interval, such as whether the opponent retains a displacement ability. A fabricated point estimate would disguise the uncertainty.

## 4. Execution thresholds

**Question.** How can mechanics create strategic pressure even when an ability remains unused?

Suppose an opponent can collect a reward worth 3 by stepping out. An attempted punish, if successful, imposes an additional loss worth 5. The collector gets zero by staying back. Let *r* be the probability of a successful punish conditional on stepping out, including whether it is attempted. The expected return from collecting is **3 − 5r**. Above **60%** the collector prefers staying back.

An increase from 55% to 65% changes the best reply. If the opponent recognizes the change, the more accurate player might land **fewer** successful punishes because fewer attempts are offered. A decline in recorded hits can accompany stronger control.

**Why this is conditional.** The defender must want to spend the ability when tested. The opponent must perceive the change. Safe collection, alternate income or protection can change the payoffs. If a punish also prevents the original reward, the formula must include that loss. In a less responsive population, exposure may persist and improvement may instead appear as additional kills.

**Link to Faker.** The Ambition case documents successful exploitation. It does not measure deterrence in subsequent matches. A deterrence study would need exposure opportunities, attempted collection, opponent beliefs or reasonable proxies, available responses and comparable cases where the threatening tool was unavailable.

## 5. Joint value

**Question.** Who deserves credit for forcing an escape and then converting it?

Consider a simplified version of the Faker–Oner sequence, with two contributions. A forces an escape. B arrives to punish. Assume the values below relative to neither contribution. These values are illustrative, not inferred from that match.

| Coalition | Value |
|---|---:|
| Neither | 0 |
| A alone | 2 |
| B alone | 1 |
| A and B | 10 |

The interaction surplus is **10 − 2 − 1 + 0 = 7**. Removing A from the completed play loses 9. Removing B loses 8. Crediting both with those removal effects yields 17 against only 10 created, because each removal destroys the same interaction.

A [Shapley allocation](https://citeseerx.ist.psu.edu/document?doi=90811fdcda3f3243fa57c0e2d14926a70e5858b1&repid=rep1&type=pdf) averages marginal contributions over the two orders. A receives (2 + 9)/2 = **5.5**. B receives (1 + 8)/2 = **4.5**. This allocation adds to 10. It is a convention for dividing a specified coalition value, not a measurement of intrinsic player skill or historical causal responsibility.

Three questions require different counterfactuals.

- **Execution.** Holding teammates' actions fixed, would another input have improved the outcome?
- **Tactics.** If one player changes the plan and teammates can respond, what coordinated alternatives become available?
- **Strategy.** If both teams can adapt, does the alternative remain profitable against the opponent's revised response?

[Foerster et al.](https://cdn.aaai.org/ojs/11794/11794-13-15322-1-2-20201228.pdf) used a counterfactual baseline with other agents' actions fixed in multi-agent reinforcement learning. It is a useful contrast with coalition allocation. Neither method reconstructs the unobserved human alternative from a single replay.

## 6. Information and commitment

**Question.** Why would a team ever reveal its intentions deliberately?

In the [hidden-route game](MOBA_Game_Theory.md#3-how-to-play-against-a-thinking-opponent), the unseen simultaneous choice is worth 2.4. A defender who sees the final route and can intercept either one reduces the attacking payoff to zero. A carrier who sees the defender irreversibly choose first can guarantee at least 4.

Now replace the route game with an assault on a defended objective. A team chooses whether to commit a protector. The defenders observe that choice and choose whether to engage. Construct the following attacker payoffs. Assume defenders minimize the attacker's payoff.

| Attacker plan | Defenders engage | Defenders concede |
|---|---:|---:|
| No protector | −4 | +5 |
| Commit protector | +4 | +3 |

The defensible comparison is **−4 versus +3** when the attacker's choice is visible. The protector changes the defender's best reply from engagement to concession. Its cost is the difference between +5 and +3 if the enemy would have conceded anyway.

**Important control.** This example shows the value of credible protection under observation. It does **not** show that disclosure itself helps. In the hidden simultaneous version, a mixture using protection 9/10 of the time guarantees 3.2, exceeding 3. The protector raises the visible guarantee relative to no protector, while concealing the actual assignment can still be better. Two separate comparisons are often collapsed into one.

A genuinely useful disclosure can coordinate allies who would otherwise hesitate. That benefit requires modeling the allied response or a cost of uncertainty. In a two-player zero-sum game with unchanged choices, handing the opponent additional optional information alone cannot improve one's own guaranteed value. [MIT, decision trees and information](https://ocw.mit.edu/courses/ids-333-risk-and-decision-analysis-fall-2021/pages/assignment-8/)

## 7. Feedback

**Question.** Which part of an early advantage should be expected to grow?

Let *G* denote the current team resource gap. Over one interval let *a* be an independent gain, *kG* additional gain enabled by the lead, *rG* compensating response and *L* an overextension loss. A local approximation is **G′ = G + a + (k − r)G − L**.

With *G* = 1,000 and *a* = 100, *k* = 0.10 and *r* = 0.05, the gap grows to 1,150 before losses. A 200-unit overextension instead leaves 950. Even a genuine positive feedback channel can coexist with a shrinking observed lead. Conversely a gap can grow through *a* alone when *k* = *r*. Growth alone cannot establish compounding.

**Where this approximation fails.** Item thresholds, hard resource limits, deaths, team concentration and base exposure make the system nonlinear. *k* and *r* are unobserved and may change after every encounter. The [Patron transition](https://deadlock.wiki/Patron) is a concrete discontinuity in defender availability. No fixed exponential forecast follows from this model.

## What would distinguish competing explanations?

| Observation | Competing explanations | Evidence most likely to separate them |
|---|---|---|
| A threatening player records fewer kills. | Better deterrence, fewer opportunities or worse accuracy. | Eligible exposures, attempts per exposure, success per attempt, and access conceded while the threat was ready. |
| Two defenders leave mid. | A forced response, a routine reset, or an unnecessary overreaction. | Timing of their departure, existing destination, spare defenders and whether the side loss was avoidable by a cheaper reply. |
| A team wins more often when grouped. | Grouping helps, or prior advantages permit safe grouping. | Similar pre-event positions, who could reach the objective, prior wealth and cooldowns, including groups that declined the contest. |
| An item's apparent counter fails. | Wrong mechanic, late use, unavailable owner, alternate enemy threat or successful bait. | Ability and item order, availability at first contact, protection range and the specific event the item was supposed to prevent. |
| A coach's recommendation works in one population. | It exploits one response policy or survives several genuinely different responses. | Comparable attempts across opponents, recorded counterplay and changes after repeated exposure. |

The distinction between a policy that usually works and a policy robust to the strongest reply is central. A search that finds a counterexample can disprove a universal rule. A limited search that fails to find one cannot certify equilibrium or safety. [Approximate exploitability research](https://arxiv.org/abs/2301.08830) studies this problem computationally. No complete best-response solver is assumed here.
