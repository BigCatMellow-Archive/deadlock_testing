# What a replay can establish

**Proposed review method.** Use this when there is actual footage or a clearly defined simulation. A conversation can establish what someone said or reasoned through. It cannot establish their live timing, attention or usual play. This method has not been validated in Deadlock.

## Start before the outcome

Pick one claim and specify what would count against it. For example, “earlier calls would have allowed follow-up” is weakened if allies were already informed or could never have arrived. Select moments by an observable starting condition, such as the use of a particular escape with an ally in the neighboring lane. Include the occasions when no follow-up was attempted. Select before looking for kills.

1. **Freeze at the last reversible choice.** Use the player's view where possible. Record what was visible, what was communicated, what could only be inferred and what remained hidden. A cue on the screen does not prove it was noticed. Keep postgame recollection separate.
2. **Compare alternatives before revealing the result.** Include staying put, covering an approach or waiting if still possible. State one plausible reply that would defeat the favored plan. Record whether the player could execute the alternative in time.
3. **Reveal the rest.** Identify the first assumption that failed. Did the opening occur, did anyone know, could they act and did the action change anything the team could use? Check the cost elsewhere. Separate facts visible only with full replay information.
4. **Preserve uncertainty.** A single clip can disprove a claim that a route was impossible by showing it completed. It cannot establish how often the route works. If timings overlap within measurement error, keep the ordering unresolved.

## Review a handoff

**Minimal record for one incident.** Use one row per eligible opportunity, including a row when nobody moves. For a joint timing study, define eligibility before either event, for example at the first approach of a wave to a specified defense. Starting only after an escape is spent can answer a conditional follow-up question but excludes cases where no opening arose. Use “unknown” when evidence is unavailable. Keep separate rows for different patches, bot settings and human matches. No player names are needed.

| Record | Why it matters |
|---|---|
| Context, patch, perspective, trigger and alternatives available then | Determines which opportunities are comparable |
| Opening time, closing event and time, other defenses | Identifies when a useful effect was possible |
| Earliest evidence of a cue or call, actual departure and first attempted effect and whether it mattered | Separates information, commitment and arrival. Merely reaching a location may do nothing. |
| Earliest feasible effect and its basis, or unknown | Distinguishes an impossible follow-up from a late one. Keep estimates separate from observed actions. |
| Opponent's reply, alternative job, benefit and loss elsewhere | Distinguishes a local success from a team gain |
| Rival explanation and the next fact that could distinguish it | Limits speculation and directs the next comparison |

**Worked hypothetical.** The opening begins at 0 and closes at 6. A call is audible at 3. The ally leaves immediately and the attempted follow-up lands at 7. That shows a one-second miss. It gives no direct measurement of how quickly the ally could have acted at 0.

- Suppose a comparable route test from the same starting state bounds travel plus setup at 4–5 seconds. Leaving at 0 would fit. Leaving at 3 would not. Check whether the ally already knew, whether an earlier call was possible and what the ally had to abandon.
- If every viable route instead takes at least 7 seconds from the initial position, communication after the opening cannot solve it. The decision worth reviewing occurred **before** the visible play.
- If an earlier departure would have revealed the attack and closed the opening at 2, the fixed deadline comparison fails. The defense must be allowed to react to the changed plan.

For repeated comparable events, tally four outcomes — opening with ally ready, opening only, ally ready only and neither as in the [overlap model](Coordination.md#the-value-of-overlap). Define readiness independently of success. An unused ability with a valid angle can count as ready even if the player declines. If readiness cannot be reconstructed, report unknown cases separately. With 8 confirmed overlaps and 4 unknowns out of 20 opportunities, the fraction is between 40% and 60% even before sampling uncertainty. A cutoff inside that interval cannot settle the choice.

Report attempted plays as a subset of eligible opportunities. Use only attempts when estimating overlap under the observed commitment policy. A declined play with an unknown opening cannot be counted as a failed attempt. A high conversion rate among attempts can accompany excessive selectivity. Declined opportunities expose what was passed up, but the payoff of attempting them remains unobserved.

## Two competitive Deadlock examples

These examples use published accounts and scoreboards. They have not been independently reconstructed from player views.

**Does taking the objective produce a lead?** The [Night Shift 6 APAC report](https://edl.gg/news/dlns-6-apac) describes Team Focus recovering against OT after a sequence of fights with Rift and Rejuvenator gains. In the final's second game, AUSKR took three Rifts and still lost. AUSKR's loss is a counterexample to the claim that three Rift captures guarantee victory. It does not imply that those captures hurt AUSKR. They might have been the best available way to slow a loss.

A useful comparison starts *before* each contest. Did a previous fight already remove the other side's ability to respond? What could the players who moved have protected instead? At the next contest, which new purchase, safer path or available teammate can be traced to that reward? The [series scoreboard](Coordination.md#a-real-scoreboard-puts-a-limit-on-the-story) cannot supply this sequence.

**Does staying alive explain the win?** At [Night Shift 53 NA](https://edl.gg/news/dlns-53-na), League, the Pocket player, recorded 16 kills, zero deaths and 44 assists in the final. His team led in souls after five minutes in both games and outscored the opponent 82–12 in kills across the series. In a [post-event interview](https://edl.gg/news/league-interview-sep-2-2026) he described team strategy review and individual Pocket practice.

The accounts fit multiple explanations. Good exits may have preserved future pressure, protection may have enabled the exits, or a large lead may have limited credible punishment. Look for committed entries with and without another player covering the exit, particularly before the lead grows. Record what the team gained while the opponent responded. Zero deaths alone cannot distinguish well-managed aggression from little exposure. The interview identifies candidate preparation methods without isolating their effects.

## Separate recognition from caution

**Measurement from signal detection theory.** [Stanislaw and Todorov](https://pubmed.ncbi.nlm.nih.gov/10495845/) describe ways to separate discrimination from response bias. For a proposed Deadlock test, define the hidden condition **before** the response. For example, at the freeze, is a second opponent actually in the specified approach zone? Establish the answer independently from a full replay. Whether an attack happens later is a poor label if the player's retreat can prevent it.

On unfamiliar clips, hide future events and ask for a prediction before any explanation. Use the same cutoff rule, comparable visibility, time budget and mix of conditions. Pair each prediction with the hidden state. A movement in a live match is an action with costs, so avoid treating every retreat as a prediction.

| Hypothetical sample | Calls danger when present | Calls danger when absent |
|---|---:|---:|
| Initial | 12 of 20 (60%) | 4 of 20 (20%) |
| Later | 16 of 20 (80%) | 8 of 20 (40%) |

Four more detections came with four more false alarms. Balanced accuracy, the mean of hit rate and correct rejection rate, stayed at 70%. This pattern is compatible with a greater willingness to say danger. It does not establish unchanged perceptual ability or prove improvement. The later policy could still be preferable when misses are particularly expensive. With equal numbers of each state, if a miss costs 5 and a false alarm costs 1, total loss falls from 44 to 28. Different prevalence or costs can reverse the comparison.

## Decide what evidence would change the diagnosis

| Suspected limitation | Discriminating comparison | Limit on the inference |
|---|---|---|
| Cue recognition | Same concept in unseen clips, with and without the relevant cue highlighted | A supplied cue changes the task. Success with help is guided evidence. |
| Choice under time pressure | Same decision class with a pause and at speed, using different matched clips | Additional time also permits more information search. |
| Execution | Separate the declared choice, onset of movement and first attempted effect and whether it mattered | A late effect can follow an on-time input if geometry changed. |
| Coordination | Compare similar windows with and without timely acknowledgment, accounting for prior positioning | Teams may communicate more when a play already looks easy. |
| Durable transfer | Revisit later without hints, change superficial features, then change one fact that should reverse the choice. Check live execution separately. | Recall, written analysis, clip recognition and match play support different claims. |

A useful practice target is a **repeated, consequential difference with a feasible correction**. If evidence cannot separate recognition from execution, prefer a comparison that distinguishes them. If a task becomes easy only after removing aiming demands, test whether the additional demand changes the decision again. There is no basis here for a fixed minimap cadence or universal practice schedule.

## Research basis and limits

- [Militello and Hutton's applied cognitive task analysis](https://web.mit.edu/16.459/www/Militello98.pdf) uses concrete incidents and simulations to identify cues, decisions and difficult judgments. [Rodriguez-Robaina and Collins](https://doi.org/10.1016/j.chb.2026.109035) used this approach with five players from one League team. Shared verbal rules can suggest what to test. They do not prove what each player perceived at speed.
- [Müller and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC11467115/) synthesized 12 sport intervention studies using video that stops before the outcome. The studies support testing anticipation on new material, with uncertainty about publication bias. Transferring this method to a MOBA with active camera control and opponents who react to decisions remains a hypothesis.
- [Vardal and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC9565695/) observed an association between spaced play and later performance across 162,417 League players. Players chose their schedules. The study cannot prescribe a Deadlock training interval or isolate the effect of reviewing a particular tactic.
