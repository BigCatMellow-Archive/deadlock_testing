# MOBA strategy research

**Purpose.** Explain how a player changes what both teams can achieve, how an opponent can undo the advantage, and which observations would distinguish competing explanations. Deadlock is the main application. League of Legends and Dota 2 supply comparisons. Coaching, companion features and player assessment are separate uses of the evidence.

## How the studies fit together

[Strategic synthesis](synthesis/README.md) follows an advantage from its creation through conversion, preservation and possible feedback. The [Team Focus comparison](synthesis/README.md#team-focus-across-five-wins) combines deaths, Rifts and crystal claims. Deaths declined in all five wins between two selected ten-minute windows. The result depends on where the comparison starts.

[Skill acquisition and internalization](../moba-coaching/research/skill-acquisition/README.md) turns a research finding into a decision a player can recognize independently. The worked cases and prompts are proposals for evaluation.

## Signals and deception

[Did they take the bait?](signals/README.md) separates drawing an opponent into a fight from misleading them. [Faker's account of facing the same unusual pick twice](signals/README.md#faker-and-the-second-exposure) shows how the question changed once the surprise wore off. In Deadlock, [132 player and hero pairings](signals/assignments.csv) reveal a simpler source of unexpected assignments. Of 14 changes where the previous player was present, at least four were inevitable given the lineups and earlier games.

**Research decision.** Check whether the predictions can all be true together. Then ask what the opponent believed and what they could still do. [An objective contest](signals/README.md#when-the-opponent-is-right-to-enter) shows how a defender can reasonably enter a fight despite anticipating a possible counterattack.

## Timing and commitment

[When is it worth keeping a move in reserve?](options/README.md) examines [54 Rejuvenator claims](options/claims.csv) across eight competitive games. In 16 of 18 sequences, the second claim was recorded in the same second as the first or the next one. That puts a limit on what a response starting after the first claim could accomplish. Three comparison games lacked charts.

**Research decision.** Separate the time a team assigns responsibility from the time a player commits to a particular target. A useful cue has to change the preferred action while that action is still possible. The [timing game](options/README.md#what-if-opponents-recognize-the-hesitation) shows why an opponent who can see the delay may change its value.

## Map pressure

[When does map pressure force a choice?](pressure/README.md) compares 17 Rift captures with Walker losses. In two grand final sequences AUSKR secured the Rift and improved its soul differential. It took the enemy middle Walker in one and lost its own in the other. The [broadcast log](pressure/broadcast.csv) records what changed on the map.

**Research decision.** Check whether a defender could answer both threats in sequence, whether another player could take one job, and what the opponent could gain elsewhere. The [two-lane model](pressure/README.md#a-one-second-change) shows how an individual can create an opening in a teammate's lane. [Interviews with Faker and Oner](pressure/README.md#how-the-same-idea-applies-to-faker) illustrate adding a response for an ally and removing one for an opponent.

## Rift economics

[What did winning the Rift actually change?](rifts/README.md) follows [17 Rift markers](rifts/windows.csv) across five competitive Deadlock games. The capturing side's soul differential improved around every marker. Seven gains shrank in the following interval. In the OT challenger, Team Focus had already moved ahead while both teams were still contesting. The [lead readings](rifts/crossover.csv) and [broadcast evidence](rifts/README.md#the-lead-changed-during-the-fight) separate the fight from the payout.

**Research decision.** Track whether an opponent could still enter, who secured the objective and how that changed the next available action. A player can still be respawning in a window with no deaths. A zero opposing capture meter gives no direct evidence of deterrence.

## Teamwork and credit

[How much teamwork can a scoreboard reveal?](credit/README.md) tests a claim against all five games of Deadlock Night Shift 6 APAC and all five games of the 2024 League Worlds final. It includes a [source manifest](credit/sources.csv), [data](credit/players.csv), [event log](credit/events.csv), [reproducible calculation](credit/analyze.py) and [results](credit/results.csv).

The extra player can make an objective safer by changing the opponent's decision to enter. In that situation the valuable contribution can disappear from kill statistics. The study demonstrates a measurement limit and develops a mechanism that could explain it. How often deterrence works in Deadlock remains open.

## Where to look

| Question | Evidence or method | What it cannot settle |
|---|---|---|
| Did the opponent misread the play? | [Player testimony](signals/README.md#what-the-players-said) and [a test for deception](signals/README.md#what-would-demonstrate-deception) | Whether the defender held a false belief without evidence from their perspective |
| When is a later choice still useful? | [Crystal timing](options/README.md#how-much-time-was-actually-available) and [team assignments](options/README.md#who-should-keep-the-option) | Whether a player saw a cue in time |
| What can the published totals establish? | [Integer optimization and event comparison](credit/README.md#deadlock-results) | Who caused a fight to succeed |
| How do players make a teammate's next move easier? | [Six Faker cases](../moba-coaching/research/MOBA_Game_Theory.md#2-what-faker-does-differently) and [timing](../moba-coaching/research/Coordination.md) | Whether those opportunities can be reliably reproduced |
| How does an opponent respond to pressure? | [Signaling, forced responses and commitment](../moba-coaching/research/Strategic_Models.md) | The probability that a particular opponent chooses the strongest reply |
| How do game rules and skill affect the answer? | [Tactics, rank and patch changes](../moba-coaching/research/MOBA_Tactics_Research.md) | Whether a current mechanic matches a historical match |
| Did a rotation force the enemy to give up a lane? | [Response timing](pressure/README.md#the-defenders-scheduling-problem) and [outside trades](pressure/README.md#from-a-scheduling-conflict-to-a-strategic-decision) | Which replies were actually available without timing and visibility evidence |
| When does a capture produce a durable lead? | [Two death-free cases](rifts/README.md#what-a-death-free-interval-hides) and [the strategic model](rifts/README.md#why-an-extra-player-can-matter) | What the best alternative would have yielded |
| What should be measured next? | [Visibility and entry](rifts/README.md#what-would-discriminate-between-explanations) and [replay evidence](../moba-coaching/research/Replay_Evidence.md) | Unobserved intentions or unplayed outcomes |

The earlier theory collection stays at its original paths so current links keep working. This directory owns empirical studies, data provenance, findings and the next research question.

## How research proceeds

This project uses the MAPSL [research playbook](https://github.com/BigCatMellow/MAPSL/blob/c306e7738d150f32b6a2efbdb2d9759ead34a454/playbook/RESEARCH.md) and [brief](https://github.com/BigCatMellow/MAPSL/blob/c306e7738d150f32b6a2efbdb2d9759ead34a454/templates/research-brief.md) at the inspected [main revision](https://github.com/BigCatMellow/MAPSL/tree/c306e7738d150f32b6a2efbdb2d9759ead34a454). The revision is a method reference. Repository authority remains with Deadlock. Use the study itself for its question, evidence, decisions and unresolved issues.

1. **Define a decision.** State what would change if the claim were true. Name the player or team, objective, decision time, information available, alternative and time horizon. For exploratory work, label the comparisons selected after looking at data.
2. **Gather observations.** Define eligibility before selecting successes. Preserve source locators, dates, units, game version if known, inclusion rules and missing fields. Keep public competition records separate from bots, ordinary ranked play and personal sessions. Never fabricate event times from totals. Keep unresolved source conflicts visible.
3. **Choose the appropriate tool.** A scheduling problem may need travel intervals. An opponent who responds to a visible move calls for a strategic model. Joint actions may require overlap counts. Assessing an intervention requires a credible comparison. Identify a missing variable that could reverse the conclusion.
4. **Test the explanation.** Search for a cheap opposing reply, a comparable failure, and a case in which the same outcome arose for a different reason. Recompute from the extract, test assumptions, and obtain independent review for substantive findings. Correct the data or model when it fails and rerun affected results.
5. **State the decision and limits.** Name what was observed, derived, assumed and left open. Link claims to their evidence. Give a recheck trigger for changing facts. Reuse the finding elsewhere only within its evidence limits.

## Evidence and continuation

| Claim or question | Evidence through 16 December 2026 | Confidence and decision |
|---|---|---|
| Each repeated hero can go to its most recent player if all are present | [Four conflicts in three lineups](signals/README.md#four-changes-were-inevitable) | Reject the rule. A player can appear in more than one prediction. The data cannot identify deliberate concealment. |
| Taking the first crystal guarantees a majority | [Two contrary splits in one game](options/README.md#an-apparent-rule-that-failed-immediately) | Reject the guarantee. Only six splits have a uniquely earlier side on the displayed clock. |
| Expert players benefit from delaying commitment | [Information and response model](options/README.md#the-decision-before-the-signal) and [player perspectives needed](options/README.md#how-to-test-deliberate-restraint) | Conditional prediction. The observed claim times cannot establish intent or a skill difference. |
| Higher average credit implies more majority involvement | [D1–D3 bounds](credit/results.csv) allow either ranking. [L3 events](credit/events.csv) give a reversal. | High for the arithmetic under the stated rules. Retire that inference. |
| Co-credit establishes a special partnership | [Faker and Oner in game five](credit/README.md#what-the-faker-example-adds) shared the minimum permitted by their totals. | The count alone is insufficient. Inspect order, cost, timing and alternative helpers. |
| The Rift payout first put Team Focus ahead in the challenger comeback | [20:31–20:43 readings](rifts/crossover.csv) and [two-sided contest](rifts/README.md#the-lead-changed-during-the-fight) | Reject under the observed clock alignment. The prospect of the reward may still have prompted the fight. |
| A Walker lost soon after a Rift fell in the same lane | [Five enemy Walker losses within 30 seconds](pressure/README.md#how-much-could-a-clock-alone-tell-us) | One same lane, one different, three unknown. Timing alone cannot establish lane or cause. |
| Extra visible cover causes opponents to concede | [Sequential model](credit/README.md#game-theory-changes-what-to-measure) and [four spectator checks](rifts/README.md#reproduce-and-audit) | Unresolved. Spectator evidence does not identify what the opponent saw or when they could still act. |
| A short-term opening compounds into a team lead | [Feedback model](../moba-coaching/research/Strategic_Models.md#7-feedback) | Open. Trace a specific subsequent change in access, income or response time. A larger gap alone cannot distinguish accumulation from feedback. |

**Next observation.** [Test the second final](pressure/README.md#transfer-and-falsification) by comparing the earliest effective middle defense with the last safe departure from the Rift. Seek an opportunity list independent of recorded captures and a defender's perspective showing when a feasible entry became unattractive. Include ignored spawns and draws. Compare [competing predictions](credit/README.md#the-next-discriminating-observation) before examining outcomes. Recheck the source and patch on the next study pass or by 15 January 2027 before using these mechanics in a current-game claim.

**Transfer test.** If timing and visibility can be recovered, compare who could actually arrive before contest closure. Then test similar decisions across opponent response speeds and teammate availability. A true visibility effect should weaken when the opponent cannot see the reinforcement in time. For League or Dota, redefine access, capture and denial under that game's rules. Changes in the ability to respond are comparable even when rewards and assist rules differ.
