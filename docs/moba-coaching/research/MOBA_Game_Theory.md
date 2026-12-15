# How elite MOBA players change the game their opponents have to play

*Research reference for the Deadlock coaching archive · Strategic interaction and competitive play*  
15 December 2026 · Unofficial coaching material

Consider two Wraith players with identical aim, items and health. Both see a vulnerable enemy in front of a Walker. Both know the enemy has an escape.

The first player tries to catch them before they can use it. The second moves to a position from which the enemy's safest escape takes them away from the Walker. If they leave, the team attacks the structure. If they stay, Wraith can threaten them with help.

Now give the defender a teammate who can clear the incoming wave safely. The second plan may fall apart. The defender can leave **without conceding the Walker**.

That third player is why game theory matters. The interesting question is what each side can still accomplish after the other makes a reasonable choice.

**Central argument.** One proposed dimension of mastery is the ability to identify which choice currently matters most, change the conditions of that choice, and recognize when someone else has changed them back. Sometimes that means winning a mechanically difficult duel. Sometimes it means making the duel unnecessary. This is a coaching interpretation, not a measured definition of elite skill.

| Research question | Start here |
|---|---|
| What makes a MOBA a dynamic strategic game? | [The structure of a MOBA](#1-the-structure-of-a-moba) |
| What the evidence actually says about Faker | [Six comparisons](#2-what-faker-does-differently) |
| When does counterplay change the optimal response? | [Strategic interaction](#3-how-to-play-against-a-thinking-opponent) |
| How do team capabilities constrain a strategy? | [The whole match in Deadlock](#4-the-whole-match-in-deadlock) |
| How does a deficit alter strategic incentives? | [Risk and adaptation](#5-when-the-scoreboard-misleads-you) |
| Which claims about expertise survive scrutiny | [The evidence](#6-what-the-evidence-supports-about-expertise) |

**How to read the evidence.** Linked interviews report what a participant said. Match reports establish events with varying detail. Research findings are limited to their samples. The models below simplify real games, and the Deadlock scenarios are analytical examples, including adapted cases from the coaching archive. None demonstrates that Faker consciously solves equations. Deadlock examples use documented mechanics, which can change with patches.

## 1. The structure of a MOBA

### The final objective gives everything else its value

In standard Deadlock, the match ends when a team destroys the opposing [Patron](https://deadlock.wiki/Patron). That gives us a way to judge a decision. Compare the futures you can plausibly reach by taking each available action, including the enemy's response.

A kill can be enormously valuable because the eliminated player was the only person who could stop the finish. A nearly identical kill can be worth very little if your team is too damaged to advance, the lanes are in poor shape and you spent the abilities you need to defend.

**A win condition is a plausible account of how this team can finish from this position.** “We scale” is a forecast. A plan needs to identify what improves, when it becomes usable, and how the team survives until then.

> Our sustained damage is sufficient to take structures if the enemy cannot reach our damage dealer. We need to force their initiator to enter from the front, preserve one way to remove them and advance behind a wave. If they can reach us unseen from two sides, the plan is unsafe.

That statement gives the enemy something concrete to disprove. They could clear the wave, attack the protector first, or make two approaches threatening at once. An explicit plan makes those replies easier to notice.

### A move, a plan and a strategy are different things

In game theory a strategy specifies behavior at the situations a player might face. The visible move is only one part of it. That distinction matters when you try to learn from a replay. [Yale's game theory lectures](https://oyc.yale.edu/economics/econ-159) cover strategies, best responses, equilibrium and sequential decisions.

| Level | Example |
|---|---|
| Move | Wraith steps onto a side angle. |
| Intended result | Prevent the defender from safely clearing a wave. |
| Contingent plan | If the defender turns toward Wraith, the partner advances. If they face the partner, Wraith pressures from the side. If a second defender appears behind Wraith, she withdraws. |
| Opposing plan | One defender clears from cover while the other blocks Wraith's exit. |
| Revision | Show the angle briefly, identify who responds, and commit only if the partner can punish that response. |

Watching only the successful branch teaches you to stand in a particular place. Studying the alternatives teaches you when that place is valuable.

### State, observation and policy

A useful mathematical approximation is a **partially observable stochastic game**. Several agents act, each receives incomplete observations, and everyone's actions jointly determine what happens next. The formal model can represent uncertainty in transitions and observations. Even with deterministic rules, hidden positions and uncertain human choices create substantial uncertainty for a player. [Hansen, Bernstein & Zilberstein, 2004](https://cdn.aaai.org/AAAI/2004/AAAI04-112.pdf)

In practical terms, distinguish five things.

1. **The actual state.** Positions, health, cooldowns, purchases, waves and objectives, including facts you cannot see.
2. **Your information.** What your screen, map, audio, prior encounters and teammates have revealed.
3. **Your beliefs.** Which unseen situations you consider plausible and what you expect people to do.
4. **Your policy.** How you act on those observations and beliefs, including when to change your mind.
5. **The next state.** What your actions and everyone else's actions jointly produce.

Two players in the same actual position can rationally choose differently if they have different information. Two players with identical information might also choose differently because only one can reliably execute a difficult sequence.

**Why this changes replay analysis.** A spectator may see an ambush while the player only knows that an enemy disappeared. A warning can justify a cheap precaution, such as moving toward cover, even when the exact route of the missing opponent is unknowable.

### The missing layer between mechanics and map strategy

Consider aiming at a moving player. During an ordinary exchange they can dodge in several directions. If you wait until they must cross a narrow opening to collect something important, the same shot becomes easier. If they decide the pickup is too dangerous, you may get the economic benefit without firing.

The skill lies partly in aiming and partly in arranging a situation where the opponent has fewer good movements. There is also a cost. While you wait, they may secure another resource or attack your partner. This interaction between mechanical execution and the circumstances that make it effective runs throughout the match.

## 2. What Faker does differently

In a [2020 interview](https://www.invenglobal.com/articles/10439/gen-bdd-faker-is-the-strongest-in-macro-chovy-plays-more-towards-scaling-if-i-can-have-both-i-can-become-the-best-player), fellow professional mid-laner Bdd singled out Faker's macro play, the management of the larger match, while describing overall ability among peers as close. He also admired Chovy's ability to build strength over time. These are compatible forms of excellence.

The evidence below supports a more specific claim. Across different teams, champions and years, Faker has demonstrated the ability to **change the job he performs**. His own accounts also reveal mistakes. We cannot isolate the share of T1's results caused by him or rank his internal reasoning against every other professional.

### A. Recognizing the moment an opponent becomes vulnerable

**2013 · Debut against Ambition.** A [retrospective with caster Erik “DoA” Lonnquist](https://www.dexerto.com/league-of-legends/what-makes-faker-the-league-of-legends-goat-10-years-after-his-debut-2094777/) describes Ambition reaching level six and attempting to evolve a Kha'Zix ability. Faker attacked during the brief vulnerability. DoA emphasized how unusual exploiting that opening looked at the time.

**Interpretation.** A player can be about to become stronger and simultaneously be vulnerable during the action required to get there. If you start evaluating after the action begins, the opportunity may already be gone. Preparing the response in advance reduces what you must decide in the moment.

**Deadlock.** A trooper is nearly dead. Your opponent can secure the floating portion of its reward by landing the final hit with [melee](https://deadlock.wiki/Melee_attack). That gives them a reason to approach. The anticipated approach can simplify aiming and cover selection before the step occurs. Vulnerability is conditional. They can decline the pickup, use a different method or have a partner covering them.

**Counterplay.** A collecting player whose partner covers the angle can make the anticipated punish expensive. This is a reason the same movement can be a mistake in one lane and an invitation to overextend in another.

### B. Recognizing when prior experience has stopped being reliable

**2016 · Worlds semifinal against ROX Tigers.** [Published team communications](https://www.invenglobal.com/articles/5387/an-exploration-of-meta-adaptation-revisiting-miss-fortune-and-leona) show that Faker initially thought ROX had selected Miss Fortune by mistake. ROX had prepared her as a support against Zyra. SKT lost game two, allowed the matchup again and lost game three. In the [post-series interview](https://www.invenglobal.com/articles/188/postmatch-team-interview-with-all-of-skt-t1), Faker described the decision to leave it available as an error. Wolf explained that prior experience with the pick had made him too optimistic about this particular pairing. SKT banned it from game four onward and won the series.

**Interpretation.** Knowing the individual parts can leave you unprepared for the interaction between them. The first loss could reflect execution, matchup or both. A second attempt is more informative if you identify what will change and what result would count against your explanation. A ban also has an opportunity cost. The series cannot tell us what would have happened with a different ban.

**Deadlock.** Your teammate Paradox keeps swapping an enemy into your team, but the opposing support uses [Rescue Beam](https://deadlock.wiki/Rescue_Beam) to retrieve the target. Successful retrieval can explain the failure even when the swap itself was well executed. One answer is to pressure the rescuer, another is to provoke the save on a lower-cost threat, and another is to change the target. If all your pressure depends on the swap, even a mediocre target may be poor bait.

### C. Separating accurate prediction from reliable execution

**2017 · Worlds group stage against EDG.** In a [post-match interview](https://www.invenglobal.com/articles/3115/skt-faker-on-game-breaking-teamfight-wolf-said-hes-going-to-initate-and-we-followed-up), Faker said he had expected an early ambush in his lane before the game began. He still died and believed he could have survived. Later, with SKT far behind, Wolf announced an initiation, the team followed and Faker identified the rapid elimination of Janna as important.

**Interpretation.** One game contains both an anticipated attack that succeeded against him and a comeback that depended on following a teammate. An accurate forecast can fail to change positioning or execution. A great player can also contribute by making another player's idea work.

**Deadlock.** Abrams’s [Shoulder Charge](https://deadlock.wiki/Abrams) can stun on a wall impact. Anticipating the charge, moving off the wall line and retaining a viable angle against his partner are three distinct accomplishments. A forecast alone cannot establish that an effective response was available or executed.

### D. Making teammates stronger through the threat of assistance

**2017 · Worlds semifinal against RNG.** Faker played Galio in all five games. He [explained](https://www.invenglobal.com/articles/3341/skt-t1-faker-i-hope-to-finish-the-final-series-within-3-games-so-i-can-go-eat-quickly) that the pick allowed him to move around the map and gave his teammates confidence. [Contemporary analysis](https://www.invenglobal.com/articles/3416/why-did-faker-pick-galio-five-times) discussed the combination of wave clear and Galio's ability at that time to reinforce an ally from afar.

**Interpretation.** Assistance can change behavior before it happens. An ally who expects protection may contest a resource they would otherwise surrender. An enemy who expects the same protection may decline an attack. A scoreboard records neither decision directly. We cannot count every attack that never happened as a successful deterrent.

**Deadlock.** Credible protection may change whether an ally can expose themselves to collect a wave. A nearby protector whose relevant ability is unavailable may look identical to an observer yet have a different effect. The closest analogy may be a nearby protector covering an exposed teammate. Galio's map reach does not transfer automatically.

### E. Creating a teammate's easy play

**2024 · LCK against Kwangdong Freecs.** In a [post-match interview](https://www.invenglobal.com/articles/18773/t1-keria-on-reaching-4000-assists-it-was-possible-because-i-played-alongside-great-players), Oner credited Faker with forcing the enemy mid-laner to use Flash, a short escape, and making the call. Oner described the resulting opportunity for his Vi as straightforward.

**Interpretation.** This sequence isolates a frequently overlooked contribution. One player removed a defense, communicated the change and made a teammate's next action easier. Compare it with forcing the same escape while Oner is elsewhere, then telling him after the opponent is safe. The mechanical accomplishment is identical. The joint result can be completely different.

**Deadlock.** An opposing Wraith who used [Project Mind](https://deadlock.wiki/Wraith) to escape has lost one defensive option. Communicating that fact with her location and an available follow-up can enable a teammate to act. Other movement options, defensive items and support may still exist. If the teammate cannot reach her, the useful action might be to secure the wave she left.

### F. Knowing when to become the initiator

**2024 · Worlds final against BLG.** In game three of the final, a T1 flank initially produced a three-on-two against durable opposing champions. The targets survived long enough for help to arrive. T1 lost the game. In game four, Faker approached from the side on Sylas, used an ability copied from Rakan to engage both opposing carries, and his team followed. The [series report](https://www.oneesports.gg/league-of-legends/t1-worlds-2024-champion/) describes both sequences. In a [Japanese-language interview](https://lolninja.net/2024/11/04/45825/), Faker described an intuitive sense that he could go and praised his teammates' follow-up.

**Interpretation.** The useful comparison is what the initial advantage could accomplish before the rest of the fight arrived. A numerical advantage against durable targets can expire. A shorter opportunity against exposed damage dealers can decide the contest. These were different compositions and game states, so the comparison suggests a mechanism without proving it.

**Deadlock.** In a nominal three-on-two, effective numbers depend on lines of fire, reloads, escape prevention and the arrival of help. If only one attacker can damage the target, the numerical advantage may expire before a kill is possible.

**A caution about leadership.** In [2022 Oner described Keria as T1's principal caller](https://www.invenglobal.com/datalab/articles/16232/t1-oner-keria-is-our-main-shotcaller-because-hes-incredibly-accurate-at-reading-the-game-the-result-of-us-four-following-his-calls-have-been-quite-stellar). In 2024 he attributed a particular call to Faker. Those statements fit together. A team can have a primary caller and still rely on the player with the best local information to initiate a decision.

## 3. How to play against a thinking opponent

The games below use the concepts in [Yale ECON 159](https://oyc.yale.edu/economics/econ-159), especially lectures 5–10, 14–18 and 21–24. All values are invented. The purpose of the math is to reveal which assumption controls the answer.

### Best responses and the value of changing the choices

A **best response** is the plan that gives you the highest expected payoff against a particular strategy of the other side. The strongest plan against someone who always chases may be dangerous against someone who turns back immediately.

Suppose your team struggles to close distance on a ranged opponent. Asking who should initiate accepts the current battlefield. A second option is to put a wave under a structure the opponent wants to keep. Now they must choose whether to approach, clear from safety, send a replacement or give it up.

Work through their cheapest satisfactory answer first. If they can clear the wave from safety, threatening the structure alone may accomplish little. A second player controlling their safe firing angle changes the choice again. The first player supplies a reason to appear. The second makes appearing costly. Either alone may accomplish almost nothing.

This is [**complementarity**](https://milgrom.people.stanford.edu/wp-content/uploads/1995/05/Complementarities-and-fit.pdf). The value of one action increases when paired with another. It explains how an ordinary wave and an ordinary position can combine to produce an extraordinary opportunity. It also explains why copying either player's movement in isolation can fail.

### When the second-best option makes the best option stronger

Suppose an objective carrier has two usable routes. A defender can block only one. Both must choose before learning the other's choice. The attacking team scores 6 for an open direct route, 4 for an open detour, and 0 when stopped. The defender wants to minimize that score. These numbers represent the entire simplified outcome, including the cost of travel.

| Attacker's choice | Defender blocks direct route | Defender blocks detour |
|---|---:|---:|
| Direct route | 0 | 6 |
| Detour | 4 | 0 |

If the attacker always uses the faster route, a defender who knows this can hold the score to zero. The detour has value even though it gives a smaller reward.

Let **q** be the probability the defender blocks the direct route. The direct route returns **6 × (1 − q)** on average. The detour returns **4 × q**. They are equal at **q = 60%**. Above that threshold, the detour is the better reply.

Now switch sides. If the attacker takes the direct route with probability **p**, blocking it leaves the attacker **4 × (1 − p)**. Blocking the detour leaves **6 × p**. Those are equal at **p = 40%**. At these two probabilities neither side benefits by changing alone. The expected attacking score is **2.4**.

Three lessons follow.

- The more profitable open route is used **less often** in this equilibrium because it is more heavily guarded.
- Against a defender who blocks the direct route 90% of the time and never adjusts, a pure detour is optimal. It yields 3.6 against 0.6. Exploiting a known habit beats mechanically following the equilibrium mixture.
- If the defender can see and intercept either route after you commit, both routes now score zero under those assumptions. If you can see their commitment first and they cannot switch, you can guarantee at least 4. The same payoffs yield different values solely because the order of observation changes.

**Deadlock application.** A [Soul Urn](https://deadlock.wiki/Soul_Urn) route depends on which intersections are defensible and how long the choice remains hidden. A stun can dislodge the Urn. A defender who can reach a common endpoint may cover both paths. In that case the two-route model fails. An escort who controls the endpoint might matter more than changing routes.

### Credibility, bluffing and the information in a move

**Credibility.** A threat is credible when following through will still make sense if tested. If chasing one defender would cause your team to lose the game in its own base, a knowledgeable opponent can ignore your apparent willingness to chase. In a sequential game, work backward from the moment someone calls your bluff.

**Cues and signaling.** An action is informative when different underlying situations produce it at different rates. A cue may be inadvertent. A strategic signal is chosen partly for its effect on an observer’s response. A deliberate advance without backup can be a bluff. A player who always advances to shoot the wave reveals little by advancing. A normally passive player who suddenly moves far beyond cover may have help. They may also have completed a purchase or noticed you spend your escape.

**A worked inference.** Suppose a defender has backup one time in four. When backed up they advance 80% of the time, and alone they advance 20% of the time. Across 100 comparable cases that produces 20 advances with help and 15 without. On seeing an advance, the chance of help rises from 25% to about **57%**. If both types advance 80% of the time, the same observation leaves the estimate at **25%**. This is [Bayesian updating](https://plato.stanford.edu/entries/bayes-theorem/) with hypothetical rates.

**Strategic complication.** Opponents who learn that you retreat whenever they advance may advance alone more often. Their behavior changes *because your policy rewards it*. A once-useful cue loses predictive value. A modest response such as stepping to cover while retaining sight can protect you from an ambush without giving away the entire wave to a bluff.

### What to reveal to allies and conceal from enemies

Consider three versions of the same situation.

1. I know the enemy used their escape.
2. My partner knows it too.
3. We each know the other is ready to punish it and have agreed on the trigger.

The third situation supports coordination the second may not. The formal concept of [common knowledge](https://plato.stanford.edu/entries/common-knowledge/) is stronger still, requiring mutual knowledge through every order of belief. A ping cannot guarantee that. A brief reply and a visible move into position can remove enough practical uncertainty.

There is tension here. Your partner needs a readable plan. The opponent benefits from reading it too. A private call can coordinate a move without showing the enemy two players walking toward the same opening. An obvious public approach may still be desirable when you want the enemy to leave voluntarily.

### Learning an opponent without imagining their thoughts

[Behavioral game theory](https://doi.org/10.1257/jel.51.1.5) studies why actual choices can diverge from equilibrium predictions. One useful application is to keep rival explanations alive.

An opponent repeatedly dives when you are low. Are they chasing low health, responding to your missing partner or waiting for your escape to be spent? If all three occurred together, three repetitions may still tell you very little. Look for a naturally occurring case where one condition differs. Avoid manufacturing an expensive test.

A lane contains repeated encounters, but each one changes health, income, information and cooldowns. A textbook repeated game often reuses the same underlying payoffs. Check what carried over before you attribute a different response to clever adaptation.

## 4. The whole match in Deadlock

### Before contact — identify the fight each side wants

Composition analysis applies even when the player has no control over hero selection. Who can start a fight? Who can prevent an attack? Who can maintain damage? Who can clear a dangerous wave safely? Who can reach a distant objective? One player may cover several jobs, but may be unable to perform them simultaneously.

Suppose the enemy has Dynamo and Abrams. [Singularity](https://deadlock.wiki/Dynamo) pulls and stuns nearby enemies. Abrams can punish particular wall angles. If your team clusters tightly to protect a teammate near a wall, you may make both jobs easier. If you scatter until nobody can assist anyone, the enemy may isolate one person instead.

Offset angles can preserve coverage of the same ally when two players can affect a pursuer without standing inside the same danger area. Geography can be a counter before anyone buys an item.

### Laning — decide what winning means

The lane serves three purposes. **Fund your team's next useful capabilities. Limit the opponent's access to theirs. Prepare a favorable next position.** They can conflict. Pushing aggressively may threaten a Guardian while moving the next valuable pickup beyond comfortable cover.

Reconsider three positions from the coaching discussion. All are ten minutes into separate hypothetical matches, with the rest of the map relatively even.

| Position | Your souls / theirs | Your Guardian / theirs | What the facts establish |
|---|---|---|---|
| A | 8,000 / 8,000 | 100% / 100% | Equal on these measures. Earlier kills do not settle present strength. |
| B | 9,500 / 7,000 | 85% / 85% | A personal income lead of 2,500. Check which purchases are already usable. |
| C | 7,500 / 8,500 | 70% / destroyed | A structure advantage and a personal income deficit of 1,000. |

**There is no unique overall ranking from this evidence.** C is ahead on destruction. B is ahead on relative wealth. Between B and C, the personal soul differential changes by 3,500. That comparison is useful. It does not price a Guardian at 3,500 souls. Doing so would also risk counting rewards already reflected in the totals.

B is more attractive if a completed item will let you repeatedly deny access or take the next structure before the opponent catches up. C is more attractive if the open lane gives your team timely access to a vulnerable Walker and the opposing personal lead cannot stop it. A could be acceptable if an opponent needed to dominate early and the even position favors your later lineup.

**Analytical distinction.** A state can be ahead on a given measure while offering no additional feasible action over the next two waves. Identifying the action clarifies whether the advantage is liquid, delayed or inaccessible.

### Harassment and zoning — place a price on the response

Suppose you forgo 100 guaranteed souls to lower an opponent from 30% health to 15%. The percentages do not settle the trade. Compare how the opponent could have farmed at 30% with what they can still collect at 15%.

A close-range opponent with poor recovery might lose access to several contested pickups. A long-range opponent might lose nothing. A third opponent might already have planned to retreat at 30%. The extra damage changes none of their choices in that case.

If you sacrifice 100 and the opponent misses 150 **because of your action**, the relative income gap improves by 50, assuming no sharing or other effects. Your own item can still arrive later. If that item is essential for a fight about to begin, the favorable relative exchange can hurt your immediate plan. The [soul collection rules](https://deadlock.wiki/Souls) also distinguish delaying access to a ground pickup from actually denying an orb. Credit only the effect you can support.

### Farm and purchases — identify the bottleneck

An extra camp has different value for someone one purchase away from surviving a dive and someone saving for a distant luxury. An extra inventory slot also has different value before and after a player's inventory fills. Under the documented [extra slot rules](https://deadlock.wiki/Extra_Slots), destroying Walkers unlocks additional item capacity for the team.

Here is one way a personal advantage can compound across players.

1. You force a defender away without spending your escape.
2. You keep the lane dangerous while a teammate finishes a purchase.
3. Together you remove a Walker before help arrives.
4. The unlocked capacity lets a different teammate add a useful tool without selling an existing one.
5. That tool keeps your team's damage dealer alive through the next initiation.
6. The surviving player can threaten another structure, creating the conditions for another cycle.

The first three steps can succeed while the next three fail. An empty slot does little for a teammate with no money. The right purchase does little if its holder gets caught first. If an enemy trades a more important objective, your local success may be a net loss. A feedback loop requires the benefit to improve the next opportunity. A sequence of events alone does not establish one.

### Counterplay — attack the dependency

| What keeps happening | What the opponent needs | First adjustment to test | What would make it fail? |
|---|---|---|---|
| Abrams drives you into a wall. | A usable line through you to the wall. | Change your position before he approaches. | Another enemy controls the open side. |
| A [Paradox swap](https://deadlock.wiki/Paradox) isolates your teammate. | A swap angle and allies ready to exploit the landing. | Break the angle or cover the landing area. | Covering it exposes both protectors. |
| Dynamo catches the whole group. | Several valuable players in reach at once. | Separate while maintaining overlapping support. | Players drift too far apart to help. |
| Your team loses a target to a save. | The rescuer is available and can act. | Pressure the rescuer or hold a second threat. | The enemy has another independent save. |

An item counter has a specific event it needs to prevent. [Knockdown](https://deadlock.wiki/Knockdown) applies a delayed stun. If the critical damage happens before that delay ends, buying it for an immediate response may fail. A preemptive use might work, subject to the target's defenses. The interaction is patch-sensitive and needs current-client verification. A counter also costs souls, a slot, attention and possibly a delayed purchase elsewhere.

### Objectives — separate creating the reward from collecting it

[Midboss](https://deadlock.wiki/Mid-Boss) makes this especially clear. Bringing it low produces a warning. Killing it gives rewards, but the descending Rejuvenator crystals can be claimed by either team after landing. Damage to the boss and control of the reward are different jobs.

Work backward from the moment of collection.

- **At landing**, who can safely claim a crystal, and who can interrupt them?
- **During descent**, which entrances or attack angles matter? Who still has the ability to deny access?
- **Before the kill**, can the enemy arrive before collection? Would finishing now help them contest?
- **Before starting**, what might they take elsewhere if they never come?

The marginal value of another player damaging the boss can be lower than the value of controlling an entrance. If a fast finish would beat enemy arrival altogether, that ranking reverses. Counting damage alone cannot distinguish the cases.

### Closing the match — recognize when the objective changes

Both Shrines must fall before the Patron can be killed. The [Patron transition](https://deadlock.wiki/Patron) also introduces a temporary invulnerable interval. Completing phase one can also shorten dead defenders’ remaining respawn timers by up to 20 seconds under the documented rules. This makes the deadline endogenous. Progress by the attacker can accelerate the return of the defense.

The relevant comparison is remaining time to finish against the first defender’s *effective* return after applying the transition. Travel, surviving damage output, remaining structures and forced delays all matter. If a defender returns but cannot affect the attackers, the deadline may be later. If one surviving defender can delay the whole team, it may be earlier.

When the finish is available, a detour to secure another resource can give the enemy a new chance to defend. When the finish is unavailable, dying for cosmetic damage can give them the next uncontested objective. The useful skill is noticing the moment your goal changes from building a future advantage to ending the match.

## 5. When the scoreboard misleads you

### The underdog's problem is relative, not absolute

In an anonymized hypothetical from the coaching discussion one team has 72,000 souls against 96,000. One allied player is dead, three allies confront four opponents, and an adjacent lane is open. An economic deficit is established. The defensive position, distribution of wealth, actual purchases, location of the remaining enemies and time to reach either front are unresolved.

The proposed side push is a hypothesis about **allocation**. It succeeds as a diversion only if the opponent values the threat enough to divert, must divert someone whose absence matters, and cannot finish the original play first. The pressure must be credible *before* the main fight becomes irreversible. The opposing team may rationally accept losing a Guardian in exchange for a base.

| Enemy's cheapest reply | What the reply reveals about the proposed split |
|---|---|
| Ignore the side and finish first. | The side threat matures too late or is worth too little. |
| Clear with a spare defender. | The push may buy income but leaves the central numerical disadvantage intact. |
| Send the central initiator and break off. | A genuine diversion is possible if the allied group can disengage or re-engage in time. |
| Send two while their remaining players safely delay. | Local numbers changed. The effective advantage may still be zero. |
| Intercept the isolated pusher and then return. | The side threat can become a resource transfer to the stronger team. |

The critical variable is the change in the opponent's **best feasible plan**, compared with what they could have done without the push. Counting how many enemy icons moved misses the quality of the substitute.

### Why being behind does not imply taking bigger risks

Suppose the team's chances of eventually winning are approximately 20% under a conservative continuation. An attempted steal succeeds 30% of the time. If successful, it leaves a 50% chance to win. If it fails, the match is lost. Its overall win probability is **15%**. Taking it reduces the chance of winning while behind.

Now change only the conservative continuation. If it leaves a 5% chance, the same attempt improves it to 15%. Nothing about the steal became easier. Its alternative became worse. These are hypothetical conditional probabilities, following the [expected utility framework](https://plato.stanford.edu/entries/rationality-normative-utility/).

The reverse implication also matters. A leading team may need to force a difficult contest when waiting favors the enemy's future composition. Current advantage, trajectory under inaction and variance of the available choices are separate quantities.

### The cost of being ahead in the wrong place

A 24,000-soul advantage concentrated in two distant players can coexist with local weakness. The reverse can also hold. Three nearby heroes may contribute little if a single defense blocks their shared method of dealing damage.

A useful decomposition of local power includes access to the target, time until first effect, sustainable output, survival, available counters and how long the situation lasts. These quantities interact. A highly equipped damage dealer with no viable firing angle can have little marginal influence until another player changes the geometry. No validated weighting converts this list into a single score.

### What determines the best strategy across skill levels?

A [study of 196 Dota 2 replays](https://andersdrachen.com/wp-content/uploads/2014/07/ieee-gem2014_submission_72.pdf) reported greater zone movement and generally shorter team distances at professional level. Its Figure 6 also shows the winning professionals spreading widely during the middle period. A [European League study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13772677/) found differences in information management, communication and spatial behavior across ranks. Rank inference, uneven samples and coarse time intervals limit interpretation.

The same maneuver can change value along at least four interacting factors.

- **Execution reliability.** If a difficult flank rarely lands, its rare spectacular result overstates its ordinary value.
- **Enemy recognition.** A feint requires an opponent who notices it and has reason to answer. A real threat can work even if unnoticed.
- **Allied coordination.** A temporary opening expires when follow-up takes longer than opponents need to recover.
- **Punishment speed.** A response that succeeds against delayed opposition can fail even when its own execution improves.

These mechanisms can move in different directions. A tactic can succeed in inexperienced matches, struggle against more attentive defenders and become viable again with practiced allies. That is an original hypothesis about interacting response times, not a demonstrated universal rank curve. Hard-bot play provides evidence about a particular bot policy. Its response to deception cannot establish how human teams update their beliefs.

## 6. What the evidence supports about expertise

The available evidence is uneven. Interviews are strongest for stated intent, event records for sequence, and comparative studies for group-level associations. None alone explains why one individual remains exceptional over an entire career.

| Claim | Evidence | What remains unproved |
|---|---|---|
| Rapid decisions matter to Faker. | [Faker's 2017 advice](https://mobalytics.gg/interviews/skt-faker-interview-worlds2017-day-2/) explicitly emphasizes fast thought and decisions. | His individual processing speed relative to peers or whether faster choices alone improve performance. |
| Attention differs across skill groups. | [Jeong et al.](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0288770) compared 11 Gold–Diamond and 9 Iron–Silver League players against AI. The higher group had wider horizontal gaze dispersion. The distribution of fixations among screen areas did not significantly differ. | A prescribed minimap-check frequency, superiority over other professionals or causation by eye movements. |
| Experienced teams may share decision shortcuts. | [Rodriguez-Robaina and Collins](https://doi.org/10.1016/j.chb.2026.109035) elicited 21 heuristics from five players on one semi-professional team, including preparation and restraint. | Generality to unrelated teams, unconscious reasoning or a causal effect of each rule. |
| Self-correction forms part of Faker's explanation of his success. | In a [2021 interview](https://www.invenglobal.com/articles/14647/t1-faker-i-think-that-im-better-at-finding-my-own-flaws-than-any-other-pros-so-i-improve-faster-and-can-do-it-longer) he emphasized detecting his own weaknesses. | A comparative measurement of his error detection or a unique training method. |

**Synthesis.** The strongest cross-case interpretation is selective flexibility. The common element across the Ambition kill, Wolf's initiation, Galio's reinforcement role, Oner's follow-up and the Sylas flank is that the valuable action depended on which teammate or opponent could still change the outcome. The ROX series also shows the limit of this explanation. Expertise can sustain an incorrect belief when prior experience feels convincing.

**Alternative explanation.** T1's coordination, champion strengths, team preparation and opponent errors account for part of the evidence. Selecting famous successes overstates reliability. A stronger comparison would sample ordinary and failed decisions by multiple elite players in matched situations, hide outcomes, distinguish information available to each participant, and include opportunities declined. The available cases do not identify an exclusive “Faker algorithm.”

The [formal models](Strategic_Models.md) stress-test common claims about pressure, commitment and team value. The [tactics research index](MOBA_Tactics_Research.md) maps these concepts to narrower mechanisms, evidence and counterexamples. The [existing field guide](../MOBA_Mastery.md) develops one application in detail.
