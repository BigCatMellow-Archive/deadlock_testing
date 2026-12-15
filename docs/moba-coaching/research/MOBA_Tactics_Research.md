# MOBA tactics and strategy research index

**Purpose** — A retrieval reference for a Deadlock coach. It connects observations to candidate mechanisms and competing explanations. It does not prescribe a lesson order, label the learner or change the current coaching checkpoint.

**Evidence reviewed through 15 December 2026.** This is a targeted narrative synthesis. The linked sources include formal models, human studies, documented matches, AI research, developer notes, community mechanics references and practitioner analysis. The strategic applications are analytical inferences unless explicitly attributed. There are no estimated Deadlock win-rate effects here.

## Find a mechanism

| Observation or subject | Primary entry | Rival explanation to check |
|---|---|---|
| A team wins duels yet loses territory | [01 Allocation](#01-allocation-across-the-map), [02 Split pressure](#02-split-pressure-and-deadlines) | The winners cannot reach or damage the relevant structure in time. |
| No one covers a lane, or everyone answers the same ping | [03 Coordination](#03-missing-and-duplicated-responses) | The task may actually require several people. |
| Teams wait around an objective | [04 Timing](#04-the-cost-of-waiting), [05 Objectives](#05-objectives-have-different-contest-rules) | Delay may favor the side with the next wave or reinforcement. |
| Enemies disappear, feint or bait | [06 Information](#06-visibility-information-and-deception) | The observer lacks coverage or the opponent has an unrelated reason to move. |
| A counter works once, then stops working | [07 Adaptation](#07-adaptation-and-exploitation), [08 Composition](#08-composition-and-counterplay) | Items and positioning changed the payoff without any change of intent. |
| A player wins lane but loses time | [09 Wave control](#09-wave-control-and-economic-denial) | The wave moved beyond the team's usable territory. |
| A fight looks favorable and collapses | [10 Force](#10-effective-force-and-target-selection), [11 Sequencing](#11-fight-sequencing-and-resets) | The nominal advantage cannot act concurrently. |
| A team is ahead and still cannot close | [12 Conversion](#12-conversion-and-compounding) | Its missing capability may be access or protection instead of damage. |
| A high-ranked tactic fails in another lobby | [13 Transfer](#13-population-and-rule-changes) | The player's execution, allies' responses and enemy punishment changed separately. |
| A metric rewards the wrong behavior | [14 Evidence](#14-causality-and-credit-assignment) | The metric may capture a consequence of leading or an opportunity that was already available. |

For seven worked derivations and counterexamples, see [Strategic models](Strategic_Models.md). For definitions and documented Faker decisions, see [Game theory and elite play](MOBA_Game_Theory.md). For the original study of a lane lead, see [the field guide](../MOBA_Mastery.md).

## 01 Allocation across the map

**Model.** In a Colonel Blotto game, two contestants distribute scarce resources across several simultaneous contests. The winner on each front depends on both allocations. In a [laboratory study of asymmetric Blotto games](https://digitalcommons.chapman.edu/economics_articles/130/), disadvantaged players sometimes left selected contests entirely undefended under a deterministic rule. Under the lottery treatment both sides divided resources much more evenly. Changing the contest rule changed the behavior.

**MOBA implication.** A losing team can be locally stronger by giving up one contest and concentrating elsewhere. The value depends on whether one more hero changes success sharply or only gradually. A single hero may delay a structure push long enough to matter. That same player may be unable to enter a defended pit at all.

**Boundary.** Standard Blotto assumes a fixed budget and a specified contest rule. MOBA heroes move between fronts, objectives interact, players differ, and a base loss can end every other contest. Counting lanes won treats a peripheral camp and an exposed Patron as equivalent.

**Spatial extension.** Effective territory consists of positions from which action can arrive before a relevant event. Walls, vertical routes, [ziplines](https://deadlock.wiki/Zipline), independent cooldowns and missing information can reverse a straight-line distance comparison. Two adjacent icons may have no shared firing angle. Two distant players may cover the same exit.

## 02 Split pressure and deadlines

**Strategy.** Split pushing creates simultaneous demands. The grouped force must threaten, stall or disengage while the separated player advances. [Riot's design discussion](https://www.leagueoflegends.com/en-au/news/dev/quick-gameplay-thoughts-march-19/) describes this as a way for an otherwise weaker team to exploit a strong individual. This is design rationale, not an estimate of success.

**Necessary timing for a diversion.** Let *S* be time until a side push causes an unacceptable loss, *R* the defender's travel and setup time, and *M* the time the defender needs to finish the current main play. If **M + R ≤ S**, the defender may finish the main play and return. If **M + R > S**, the defender cannot finish the main play first and then cover the side. A genuine conflict also requires ruling out covering the side first and returning in time, remote coverage and substitute defenders. Both losses must be worth preventing.

With *S* = 14, *R* = 6 and *M* = 7, the defender can cover both with one second to spare. If a teammate safely delays that defender for three extra seconds, the combined requirement rises to 16. The value of the delay comes from crossing a deadline. These are invented timings.

**Competitive observation.** In game five of the 2013 International final, Alliance's s4 interrupted defensive teleports during the deciding push. A [contemporary account reproduced on Steam](https://store.steampowered.com/news/posts/?appids=570%26enddate%3D1378018800%26appgroupname%3DDota%2B2&enddate=1407960008) describes one of the interruptions as incidental. The strategic effect is documented more clearly than the intention.

**Deadlock transfer.** Delaying a return path, maintaining a threatening wave or forcing someone to defend a Walker early can all change *S*, *R* or *M*. The Dota teleport interaction itself does not transfer. A defender already positioned at home can eliminate the conflict.

## 03 Missing and duplicated responses

Three situations that look like bad teamwork have different incentive structures.

| Structure | Why the failure occurs | Distinguishing evidence |
|---|---|---|
| Shared-interest coordination | Both players benefit from acting together. Each fears going alone. | One credible confirmation changes both decisions. |
| Volunteer’s dilemma | One contribution is enough. Everyone benefits but the contributor bears a private cost. | Each person prefers another player to sacrifice their own resource or position. |
| Duplicate response | Several players act on stale information. Additional arrivals add little. | A second response began before the first became visible. |

**Formal distinction.** [Diekmann's volunteer's dilemma](https://doi.org/10.1177/0022002785029004003) assumes a collective benefit *B* and a personal cost *C*, with 0 < C < B. In the symmetric independent mixed equilibrium with *n* identical players, an individual volunteers with probability **1 − (C/B)^(1/(n−1))**. The derivation equates the cost of volunteering to the benefit lost if nobody else volunteers. The game also has asymmetric pure equilibria where one person reliably does the job.

A group of equally committed teammates optimizing one common payoff may have **no private incentive conflict at all**. An uncovered lane does not establish selfishness. Treating every missed assignment as free riding confuses beliefs, information and incentives.

**Evidence on teams.** [Ching, Forti & Rawley](https://doi.org/10.1287/orsc.2020.1376) found complementarity between specialist roles and familiarity in Dota 2. Better pregame hero choices remain a rival mechanism. [Leavitt, Keegan & Clark](https://www.brianckeegan.com/assets/pdf/2016_CHI_ping.pdf) found nonlinear associations between pings and performance across 10,293 League matches. Neither result specifies an optimal number of pings.

## 04 The cost of waiting

**Formal analogy.** A [war of attrition](https://ocw.mit.edu/courses/14.126-game-theory-spring-2024/mit14_126_s24_lecture_12_bargaining.pdf) involves a prize, costly waiting and the possibility that the opponent concedes first. In a MOBA standoff the two sides seldom pay the same cost per second.

- A lane progressing toward one team's Walker creates an external cost of remaining grouped.
- A player about to return, a delayed purchase or an important ability recovering can make waiting temporarily beneficial.
- Pressure on the only safe exit can make withdrawal progressively more expensive.
- A team showing every hero may give up information even during a damage-free standoff.

**Implication.** If waiting improves one side's relative position, that side can rationally refuse a superficially favorable opening. When both teams benefit from waiting for different reasons, the next decisive event may be a change of available actions. A pure attrition model with positive waiting costs then misses the mechanism.

**Updating after new information.** An early commitment to contest can become poor after the enemy reveals more defenders. Travel already spent is a sunk cost. The revised comparison includes remaining travel, escape risk, available rewards and the alternative use of the next few seconds. The exposed position created by prior travel is a current cost and still matters.

## 05 Objectives have different contest rules

**Mechanics.** These are community-documented rules, cross-checked against developer updates where cited. Numerical timings and rewards are intentionally omitted. The tactical implications are hypotheses.

| Deadlock objective | Mechanic that changes incentives | Strategic implication | Failure of the simple model |
|---|---|---|---|
| [Unstable Rift](https://deadlock.wiki/Unstable_Rift) | Additional bodies do not accelerate progress. Both sides can build progress, but claiming requires sole presence. Occupants are revealed on the map. | One occupant plus someone covering entry can outperform several occupants when uncontested. Displacement near completion can be especially valuable. | An apparently spare second player can be essential if the first is displaced or eliminated. |
| [Soul Urn](https://deadlock.wiki/Soul_Urn) | Delivery crosses the map. Stuns and some melee interactions can dislodge it. Delay can decay its value. | Protecting the destination and crossing can be distinct responsibilities. A defender can benefit from delay without winning a fight. | Two routes sharing an interception point may offer only one real choice. |
| [Midboss](https://deadlock.wiki/Mid-Boss) | Attackers reveal progress through a warning. The kill and later crystal claims are distinct, and either side can claim crystals. | A force can start, turn on entrants, disengage, finish fast or reserve control for collection. | A delayed turn can instead give the opponent a clean finish. The killing side also receives value independent of crystals. |
| [Walker](https://deadlock.wiki/Walker) | Destruction changes inventory capacity under the [documented slot rules](https://forums.playdeadlock.com/threads/11-21-2025-update.90383/). Nearby defenders also benefit from the structure. | Removing one can improve future purchases for several teammates. A dive near a standing defense has different payoffs. | An unused slot has little immediate combat value. A cross-map response can cost more. |
| [Shrines](https://deadlock.wiki/Shrines) and [Patron](https://deadlock.wiki/Patron) | Access conditions, lane reinforcement and the Patron's invulnerable transition separate stages of a finish. | Partial progress can change future wave pressure even if a full finish is impossible. | The defenders' effective return may occur halfway through the sequence. |

**Practitioner corroboration.** A [Deadlock analysis by PeerContent](https://www.fpslounge.com/lessons/peercontent-gather-information-prevent-overallocating) recommends using height to identify an uncontested Rift and releasing unnecessary players early. Its mechanical premise is checkable. Its claim about the typical opposing response is experience-based.

**Research lead, low confidence.** A [2026 preprint by Gao and colleagues](https://borowiecki.dev/pdf/2610.33626) reports 164 professional League games and 2,994 team setups. Trailing teams left the objective area empty more often at certain post-spawn times. The fitted allocation model reproduced only about a quarter of the commitment gap, largely through state variables. Its outcome associations do not identify the causal value of conceding. This is a mirror copy of a preprint, not independent validation of its dataset or conclusions.

## 06 Visibility, information and deception

**Deadlock mechanic.** The [minimap reference](https://deadlock.wiki/Minimap) distinguishes geometric line of sight, reveal from particular actions and on-screen visibility. Shooting a defense can reveal the attacker. Absence of a map icon is therefore ambiguous. A player can infer a threat from a changing wave without observing the responsible hero.

**Value of information.** In a static decision problem, an optional free signal has nonnegative expected value because it can be ignored. Formally, maximize expected payoff separately after each signal, average those maxima, then subtract the best expected payoff without it. A real scouting move costs time and may reveal the scout. The action can also provoke a response. The free-signal result alone cannot justify it. [MIT decision analysis](https://ocw.mit.edu/courses/ids-333-risk-and-decision-analysis-fall-2021/pages/assignment-8/)

**Measurement.** [Chitayat and colleagues](https://eprints.whiterose.ac.uk/170119/1/WARDS_SAI_3_.pdf) compared a port of League's vision score with a contextual ward model in Dota 2. The latter performed better on predictive tasks. This supports distinguishing the relevance of acquired information from its quantity. It does not transplant ward rules into Deadlock.

**Deception.** A feint needs an observable cue, a plausible threat and an opponent who can profitably react. A concealed flank needs the opposite information condition. A delayed flank can be intentional synchronization, a slow route or a player waiting for evidence. A causal claim about deception needs some evidence of the belief or response that changed.

## 07 Adaptation and exploitation

**Baseline versus exploitation.** A minimax policy protects a worst-case value against opponents in the specified model. A best response targets a particular opposing policy. Neither is synonymous with passive play. Either can call for aggression. The [two-route example](MOBA_Game_Theory.md#3-how-to-play-against-a-thinking-opponent) shows how observability changes the equilibrium.

**Adaptation cycle.** A recurring attack opens against a defender who immediately retreats. Repeated use teaches the defender to hold cover. A second attacker begins punishing the stationary position. The defender starts conceding earlier to avoid the combined threat. The same early retreat now has a different cause. Comparing only the first and last movements would hide the strategic change.

**AI evidence, bounded.** [OpenAI Five's technical report](https://cdn.openai.com/dota-2.pdf) describes self-play, training against prior policies and a restricted version of Dota 2. It demonstrates a way to test a policy against more than its latest rival. It does not establish that humans should reproduce the system's training volume or tactics. Against a fixed bot response, repeatable success may identify an exploitable policy rather than a transferable advantage.

**Counterfactual limit.** The stronger the habit-specific exploit, the more it can depend on a response that disappears after one success. Evidence of adaptation requires comparing similar states before and after exposure, with changed cooldowns, resources and third-party intervention treated as alternatives.

## 08 Composition and counterplay

Two drafting studies capture different constraints. [Chen et al.](https://arxiv.org/abs/1806.10130) modeled alternating hero selection with tree search and a learned evaluator. The authors explicitly identified missing player-specific skill as a limitation. [Lee et al., DraftRec](https://arxiv.org/abs/2204.12750) modeled both player preference and lineup interactions using League and Dota 2 data. Recommendation accuracy and predicted match outcomes cannot establish that assigning an unfamiliar hero would increase an individual team's win rate.

**Transfer.** Deadlock selection rules need not resemble either draft. The useful abstraction is a portfolio of capabilities and dependencies. A single player supplying both initiation and emergency protection creates a conflict if both require the same commitment. A second protector may be worth more than another source of initiation because it lets the first player safely leave the back line.

| Strategic approach | How it expects to win | Opposing strategy that can undermine it |
|---|---|---|
| Pick | Isolate a vulnerable target before a full fight develops. | Move in mutually supporting pairs, preserve a save or decline the isolated route. |
| Poke and siege | Force opponents to spend health or leave before contact. | Start decisively before repeated damage accumulates, recover efficiently or clear from a safer angle. |
| Dive | Reach high-value targets quickly enough to remove their output. | Spread, deny access, preserve defensive control or attack the exposed follow-up. |
| Front-to-back | Sustain damage on reachable threats while keeping the principal damage source alive. | Create a second credible attack angle or force a move through poor terrain. |
| Counter-initiation | Allow the opponent to commit first, then exploit their limited exits. | Apply objective pressure without entering, use a cheaper first threat or wait for the defense to reveal itself. |
| Split pressure | Make one enemy group unable to cover two losses. | Force a faster finish, find a cheap substitute defender or isolate the separated player. |

These are analytical archetypes. A lineup can switch approaches within the same fight. A counter is only meaningful if it acts before the protected event, can reach the relevant target and remains available after earlier exchanges. A nominal counter can create exploitable dependence when everyone assumes its owner is always able to act.

## 09 Wave control and economic denial

Wave state determines where the next resource can be claimed, which player must expose themselves and whether either side can spend time elsewhere. The key variables are current location, relative wave strength, arrival of reinforcements, structure contact, time until rewards expire, defender clear speed and presence of a second lane partner.

| Term | Mechanism | Condition that reverses the usual benefit |
|---|---|---|
| Fast push | Remove the opposing wave to advance and release time. | An opponent clears cheaply while the pusher has no productive use for the interval. |
| Slow push | Preserve enough allied survivors for successive waves to accumulate. | The opponent thins the wave, intercepts it, or the expected convergence never occurs. |
| Freeze | Maintain a favorable meeting point by managing surviving unit strength. | The opponent can obtain equivalent income elsewhere or use the time to create a larger threat. |
| Crash | Bring a wave into defensive contact, occupying attention or damaging a structure. | Defense clears without committing the resource the attacker wanted to draw. |
| Bounce | A previous push changes where subsequent waves meet and may send pressure back. | Spawn timing, unit survival, structures or player intervention prevent the return. |
| Priority | The ability to act first elsewhere at an acceptable local cost. | A nominally pushed player is too low, lacks a safe route or would lose the return wave. |

**Deadlock-specific dispute.** [PeerContent favors pushing in most reviewed situations](https://www.fpslounge.com/lessons/peercontent-push-wave-instead-freezing), while acknowledging exceptions. The coaching archive correctly identifies how advancing can destroy a favorable zoning position. Both can hold when time released by pushing and value of denial differ. The disagreement concerns their frequency and magnitude under Deadlock rules. No controlled Deadlock estimate of those quantities was located.

**Accounting.** The [developer bounty change](https://forums.playdeadlock.com/threads/11-21-2025-update.90383/) and [current community description](https://deadlock.wiki/Souls) separate contestable floating value from team-owned ground pickups. In an illustrative one-on-one comparison, transferring a reward worth *x* from one side to the other changes the relative gap by **2x** compared with the opponent receiving it. Making an otherwise collected reward disappear changes the gap by **x**. Delaying collection until both teams can still buy in time may change neither. Sharing, eligibility and alternative income have to be included in a live calculation.

**Individual versus team economy.** A personal increase can be a redistribution if an ally would have collected the same resource. An otherwise expiring wave is different from a camp that will remain safe. Immediate purchase thresholds, expected theft, travel and the next spawn can each reverse the ranking. A named route is only as good as the alternative income it displaces.

## 10 Effective force and target selection

**Model.** For a candidate target over a given interval, estimate each attacker's earliest useful effect, duration of usable access and probable output during that access. Compare combined output with survivability, saves, escape and incoming reinforcement. A shared deadline matters more than the number of heroes in the area. An area control effect can also have joint value that resists simple addition.

| Target priority | Reason it can be correct | Reason it can be wrong |
|---|---|---|
| Highest sustained damage | Its removal sharply reduces future enemy output. | Reaching it consumes every escape and leaves no follow-up. |
| Exposed front player | Safe damage can create the first numbers advantage. | The target can absorb the entire exchange while enemy damage operates freely. |
| Protector | One removal or forced save exposes several future targets. | Driving the protector away temporarily may achieve the same effect at lower cost. |
| Initiator | Denying entry protects several allies at once. | Control spent after their decisive ability may accomplish little. |
| Objective specialist | Excluding them changes the probability of securing a contested reward. | The objective may already be lost or another player can replace them. |

**Deadlock detail.** [Cover, stamina, enemy items and trooper damage](https://www.fpslounge.com/lessons/peercontent-five-parts-good-trade) appear together in practitioner analysis of trading. A side angle can punish cover facing the front. It can also lengthen the angle holder's return to support. Crossfire is useful when the target cannot cheaply block both attackers and both can act in the same interval. Two sightlines that exist at different times do not impose that simultaneous choice.

**Why a headcount formula is insufficient.** A simple model where every additional attacker continuously focuses any defender can produce large advantages for concentration. Occlusion, invulnerability, area effects, interruption, forced movement and delayed damage violate those assumptions. There is no general conversion from a 4v3 to a win probability.

## 11 Fight sequencing and resets

**Initiation** commits the first material resources. **Follow-up** exploits the resulting exposure. **Peel** removes or delays a threat to an ally. **Disengagement** breaks contact. **Re-engagement** exploits the state after the first exchange. These describe tasks, not permanent identities. One hero can change jobs after one cooldown is spent.

- **Layering control.** Two overlapping effects can waste usable duration against one target. Overlap can still be rational if it prevents an escape during an uncertain handoff, supplies damage or controls different targets.
- **Trading cooldowns.** Forcing a save can immediately concede ground or an objective to the attackers. If the only gain is that the save is temporarily unavailable, the attackers need another meaningful threat before it recovers.
- **Resetting.** A retreat can restore formation, wait out temporary effects or break pursuit. It can also surrender a nearly complete contest or give the enemy a more important ability back first.
- **Turning.** An objective attempt sometimes serves to draw entrants into a difficult approach. The moment damage switches from the objective to the entrants, the team risks losing progress or exposing the reward. A credible finish changes the opponent's incentive to enter.

**Comparative case.** The [Na’Vi vs. Invictus Gaming sequence at TI2](https://store.steampowered.com/news/posts/?appids=570%26enddate%3D1378018800%26appgroupname%3DDota%2B2&enddate=1407960008) involved a strong opening followed by defensive item use, repositioning and a stolen opposing ability. The opening and the response were different contests. In Deadlock a displaced enemy can still have a defensive response available, and the displacement may move them away from allied damage. These are analogous role changes, not equivalent ability interactions.

## 12 Conversion and compounding

Three distinct mechanisms commonly get called a snowball.

1. **Accumulation.** Repeatedly collecting 50 extra hypothetical souls for six waves yields 300. The rate never rises.
2. **Threshold.** The extra 50 completes an item in time for a fight. The discrete advantage may disappear when the other player also completes a purchase.
3. **Feedback.** The purchase makes later contests easier, increasing future collection or denying access. Compounding requires the earlier gain to improve a later rate or probability. The result may saturate when safe resources are exhausted.

A team can turn concentration into a collective advantage by giving a scarce resource to the player whose next purchase changes everyone's feasible actions. It can also make the team fragile by putting essential output and a large fraction of its wealth in one exposed player. Wealth distribution and functional redundancy matter independently of total wealth.

**Feedback can oppose the leader.** [Valve's Shrine change](https://forums.playdeadlock.com/threads/01-30-2026-update.102822/) ties stronger wave pressure to lane-specific Shrine progress. The [Patron transition](https://deadlock.wiki/Patron) can shorten dead defenders' remaining respawn times. The attacking team's progress changes both its future pressure and the opposition's availability. Treating the original respawn timer as fixed can reverse the finish assessment.

## 13 Population and rule changes

**Patch intervention.** [Riot's patch 25.05](https://www.leagueoflegends.com/en-us/news/game-updates/patch-25-05-notes/) introduced explicit early penalties for particular lane swaps. It documents how a designer can change the incentives supporting a competitive convention. It does not establish that the tactic was always optimal before the patch or that Deadlock has the same rules.

**Population dependence.** Effective play depends on whether allies recognize a signal, whether opponents can punish it and whether the initiating player can execute the alternative. Passive defenders may allow repeated greed. Inexperienced defenders can also make elaborate baits worthless because they ignore the intended signal. A player can have excellent execution in a weakly coordinated group. Rank is an imperfect proxy for these separate factors.

**Transfer boundary.** Concepts such as access, commitment and response time transfer more readily than camera habits, champion roles or exact timings. Competitive League and Dota examples here feature five-player teams. Deadlock introduces a sixth player, vertical movement and third-person sightlines. A spare defender, a second overlapping route or a different information channel can change the solution.

## 14 Causality and credit assignment

**Selection problem.** Successful diversions appear in highlight reels. Failed attempts and reasonable decisions to stay are often missing. Objective winners may already have had nearby allies, stronger vision or a prior lead. A win rate conditioned on taking the objective does not estimate the effect of starting it.

**Reverse causation.** A [Dota 2 paper on simultaneity bias](https://ieee-cog.org/2020/papers2019/paper_129.pdf#page=8) found large differences between naïve and adjusted estimates for tower damage. Winning lets teams damage structures. The instrumental-variable approach depends on identification assumptions and does not settle the marginal value of a specific Walker attack.

**Metric choice.** A [Dota 2 teamfight prediction study](https://ieee-cog.org/2022/assets/papers/paper_44.pdf) defined encounters partly through spatial and temporal criteria. Such segmentation can miss the player who kept reinforcements away, never entered the fight radius or forced an unnecessary defense elsewhere. Event boundaries change who receives credit.

**Reward design.** [Ng, Harada & Russell](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf) established conditions for policy-preserving reward shaping in Markov decision processes. There is no comparable guarantee that maximizing kills, damage, calls or rotations preserves a winning human team policy. A farming target can reward abandoning a decisive fight. A low-death target can reward refusing a necessary risk. This is an analogy to incentive design, not a theorem about human players.

**Evidence standard for future claims.** Separate the state before the decision, actions available to each side, a plausible comparison, the observed response and the later effect. A credible rival explanation belongs beside the favored one. Distinguish a missing opportunity from a choice declined and a failed execution from a bad forecast. Textual discussion alone cannot establish a player's live decision frequency or capability.
