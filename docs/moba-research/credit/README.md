# How much teamwork can a scoreboard reveal?

**Decision · 15 December 2026.** Use kill and assist totals to find questions for replay review. Do not rank teams by “coordination” from these totals. In all three Deadlock series examined, the winning team averaged more players credited per kill. In **all three**, exactly the same player totals allow the losing side to have a higher fraction of kills involving a majority of its roster. The distinction survives using every player's individual kills and assists.

[Data sources](sources.csv) · [Player totals](players.csv) · [League events](events.csv) · [Computed bounds](results.csv) · [Reproduction](#reproduce-the-study) · [Research program](../README.md)

## The question and the evidence standard

Can a team with more credited players per kill be said to bring most of its team to more of its kills? There are two gaps. A mean can hide very different distributions. Even perfect knowledge of credits would leave physical presence, purpose and causal contribution uncertain.

For the first gap, ask whether **every** assignment of kill credit consistent with the published totals ranks the two teams in the same order. For the second, identify a tactical change that can benefit the team while reducing the observed statistic.

This is an exploratory study of two deliberately chosen competitions already discussed in this repository. All series in one Deadlock event and all games in one League final are included. They provide different levels of detail. Neither sample represents its game, rank distribution or current patch.

## Deadlock results

At [Deadlock Night Shift 6 APAC](https://edl.gg/events/deadlock-night-shift-6-apac), Team Focus played the [qualifier on 9 December](https://edl.gg/events/deadlock-night-shift-6-apac/series/qualifier-1-deadlock-night-shift-6-apac-series-1) and the challenger and final on 11 December 2026. Team Focus won all five games. The 36 player-series rows cover 304 team kills. The qualifier and final each combine two games. The challenger is a single game. No game boundaries were inferred from combined totals.

One credit means a kill or an assist on that kill. The mean equals one plus total assists divided by team kills. The last column counts kills crediting **at least four of six** players. It gives the smallest and largest possible counts in the model, not a forecast or a confidence interval.

| Series and scoreboard | Team | Kills | Assists | Mean credited | Possible majority kills |
|---|---|---:|---:|---:|---:|
| [D1 qualifier](https://edl.gg/events/deadlock-night-shift-6-apac/series/qualifier-1-deadlock-night-shift-6-apac-series-1) | Team Focus | 92 | 243 | 3.641 | 20–81 |
| D1 | Glorp Stone | 43 | 90 | 3.093 | 2–30 |
| [D2 challenger](https://edl.gg/events/deadlock-night-shift-6-apac/series/challenger-1-deadlock-night-shift-6-apac-template-challenger) | Team Focus | 40 | 126 | 4.150 | 16–40 |
| D2 | OT | 20 | 44 | 3.200 | 2–14 |
| [D3 final](https://edl.gg/events/deadlock-night-shift-6-apac/series/grand-final-1-deadlock-night-shift-6-apac-template-grand-final) | Team Focus | 67 | 202 | 4.015 | 23–67 |
| D3 | AUSKR | 42 | 109 | 3.595 | 9–36 |

**A check by hand.** Team Focus had 269 credits in the final. If each kill credited only three players, that would account for 201. Each kill can add at most three above that baseline. Accommodating the remaining 68 therefore requires at least 23 kills crediting a majority. The optimization verifies that 23 actually works even with each player's individual totals fixed.

**Two incompatible interpretations fit.** In one permissible assignment Team Focus records 23/67 (34%) and AUSKR 36/42 (86%). In another Team Focus records 67/67 (100%) and AUSKR 9/42 (21%). These are possible credit tables. Neither reconstruction is being asserted as match history. Respawns, individual game splits and locations could rule some tables out.

A team can accumulate many assists in a few crowded fights and still take numerous isolated picks. More importantly, someone cutting off a reinforcement route can create a numerical advantage without receiving any credit. This second explanation cannot be adjudicated by recovering the credit table alone.

## League provides a check against recorded events

The [2024 Worlds final](https://gol.gg/game/stats/62816/page-summary/) between T1 and Bilibili Gaming (BLG) has game-level scoreboards and kill timelines. The 50 player-game rows reconcile to 104 kills. For each side, the first range uses individual kills and assists alone. The number after it counts kills that actually credited **at least three of five** according to the timeline.

| Game and event log | Winner | T1 range → observed | BLG range → observed | Faker and Oner shared credit, kills and assists alone → observed |
|---|---|---|---|---|
| [1](https://gol.gg/game/stats/62816/page-timeline/) | BLG | 0–1 → 1/3 | 10–18 → 14/18 | 0–0 → 0 |
| [2](https://gol.gg/game/stats/62817/page-timeline/) | T1 | 9–18 → 15/18 | 2–3 → 2/3 | 8–12 → 9 |
| [3](https://gol.gg/game/stats/62818/page-timeline/) | BLG | 2–3 → 2/3 | 10–17 → 15/17 | 1–2 → 1 |
| [4](https://gol.gg/game/stats/62819/page-timeline/) | T1 | 8–14 → 12/14 | 4–10 → 8/10 | 5–8 → 6 |
| [5](https://gol.gg/game/stats/62820/page-timeline/) | T1 | 5–12 → 10/12 | 4–6 → 5/6 | 7–9 → 7 |

**A real reversal.** In game three, T1 averaged 3.667 credits to BLG's 3.647. BLG had the higher majority share, 15/17 against 2/3. T1 had only three kills, so a single event changes its share by a third. In game five the shares tie at 5/6, although BLG averaged 3.833 credits against T1's 3.000. The two statistics answer different questions. All ten observed counts fall within the computed bounds, a consistency check using the same provider.

**What would one more field buy?** The [results](results.csv) include a second run fixing each player's solo kills. The six unassisted events in the logs match the six solo entries across the five games. Treating blank solo cells as zero narrows six of ten team intervals. For T1 in game one the count becomes exactly one, but in game five neither range shrinks. Summing upper minus lower across the ten sides gives a total width of 48 kills before and 40 after. That measures remaining ambiguity in counts, without weighting by game length or assigning probabilities. Only game one forces the winner to have a higher majority fraction, with or without the additional field. For the next data collection effort, individual event records would answer more of this particular question than another aggregate.

### What the Faker example adds

In [game five](https://gol.gg/game/stats/62820/page-fullstats/), Faker had credit on 10 of T1's 12 kills and Oner on nine. Any two sets of these sizes must share at least 10 + 9 − 12 = **seven** and at most nine. The recorded seven is the minimum possible. High co-participation alone adds little evidence for a special partnership here. The minimum is a mathematical constraint, not evidence that the pair avoided each other or lacked synergy.

Time adds information. Four of those seven shared credits came between **29:02 and 29:17**. Another two came at 31:21 and 31:24. In the earlier sequence Faker killed Knight with Oner and Zeus credited, then Oner took the following three kills with Faker credited on each. Roles changed within seconds. Kill order cannot reveal who initiated, communicated, saved a teammate or removed an escape.

For an explicit sensitivity check, group consecutive shared credits within a game when the gap is at most 5 seconds. The seven become three groups. A 2-second rule yields seven groups. Neither rule identifies actual teamfights. A [Dota 2 study of fight detection](https://ieee-cog.org/2022/assets/papers/paper_44.pdf) also incorporates spatial information. Counting seven independent coordination decisions would give too much weight to one short sequence.

**Transfer boundary.** The counting argument transfers across team sizes. Assist rules, kill frequency, movement and objective rewards can differ. A cross-title leaderboard of these rates would mix mechanics with behavior. The [competitive accounts](../../moba-coaching/research/MOBA_Game_Theory.md#2-what-faker-does-differently) supply other possible mechanisms, including protection, setup and adaptation.

## Game theory changes what to measure

**Original model.** Consider a Deadlock team approaching a Rift, or a League team approaching a neutral objective. An additional teammate can stay in lane, visibly cover an entrance, or arrive unseen. Visibility changes the other team's choice. To isolate one effect, compare only staying and visible cover first. The defender observes the assignment before choosing. Payoffs below are invented net values to the attacking team, with the foregone lane already charged. The defender minimizes this value.

| Attack plan | Defender contests | Defender concedes |
|---|---:|---:|
| Stay in lane | −3 | +6 |
| Cover visibly | +4 | +2 |

By [backward induction](https://oyc.yale.edu/economics/econ-159/lecture-13), the defense contests the first plan and concedes to the second. The attacking team prefers cover, gaining five units relative to staying. If concession produces no combat, the extra player causes the largest improvement in this comparison **without generating a single assist**.

**Challenge the model.** Add an opposing cross-map finish worth −5 to the attackers when the cover player leaves and +1 if that player stays. Now cover yields −5 and staying yields −3. The conclusion reverses. If the assignment is hidden, the defender cannot condition its first choice on it. Use [the simultaneous and sequential comparison](../../moba-coaching/research/Strategic_Models.md#6-information-and-commitment) before attributing an effect to visibility.

There is also a behavioral alternative. Suppose defenders contest with a fixed probability *p* regardless of what they see. Cover earns 2 + 2p, staying earns 6 − 9p. Cover wins above **4/11**. The same visible move could succeed through deterrence against responsive opponents or through combat against opponents who contest habitually. The second population could produce more assist credit. Rank alone cannot tell the mechanisms apart.

### The next discriminating observation

The [event report](https://edl.gg/news/dlns-6-apac) describes fights and objectives during Team Focus's recovery against OT and three Rift acquisitions by losing finalist AUSKR in game two. Those reports motivate the question. They do not show that coverage caused a concession or that taking a Rift was a mistake.

Start by reviewing **all** Rift opportunities in the OT–Team Focus game, including ignored spawns. Record the patch, game clock and each side's information before the additional player leaves. Compare visible coverage, concealed coverage and staying. Record when an enemy could see the cover, whether a contest was feasible, entry or withdrawal time, control obtained and the lane or objective surrendered elsewhere. Check [the documented Rift rules](https://deadlock.wiki/Unstable_Rift) against the match patch before attributing visibility. Use [the replay method](../../moba-coaching/research/Replay_Evidence.md) for missing perspectives and uncertain times.

| Explanation | Evidence that would favor it | Evidence against it |
|---|---|---|
| Deterrence | A feasible contest is abandoned after cover becomes visible. The attackers keep meaningful control. | Opponents were already retreating or unable to arrive. |
| Reinforcement | Opponents enter anyway and the helper prevents displacement or protects a necessary action. | The helper arrives after control is decided. |
| Selection | Safe contests attract extra teammates because a prior fight already eliminated opposition. | Contest ability and prior advantages were comparable before assignments diverged. |
| Diversion | The opponent deliberately accepts the loss and gains more elsewhere. | No feasible exchange or corresponding gain is visible. Intent remains uncertain without a call or account. |

This is a proposed event study. Match footage and player perspectives have not been coded. Treat unobserved options as unknown. A small sample can reject an impossible timing story before it can estimate a typical effect.

## Reproduce the study

The frozen extract is sufficient offline with Python, NumPy and SciPy with MILP support. Tested with SciPy 1.17.0. From this directory run the analysis to print CSV, then run the tests separately.

```sh
python analyze.py
```

```sh
python -m unittest -v
```

**Source record.** All public sources were consulted on 15 December 2026. Series dates were rechecked on 16 December. [sources.csv](sources.csv) gives the scoreboard, winner, number of games and available timeline per ID. For D1–D3 read the two roster K/D/A blocks in EDL and take results from the event bracket. For L1–L5 use Games of Legends' Player, Kills, Deaths, Assists and Solo kills rows and the final summary. Match timeline icons within each game to named killers and victims. In game two Keria was the sole remaining unmatched player and icon. Record game clock, killer, victim and assisting players in [events.csv](events.csv). Each of these League names is one token. Preserve repeated timestamps and exclude structure and neutral events. Reconcile every player's three counts before analysis. These are curated extracts, with no automatic web refresh. Provider pages can change.

**Operations research.** [analyze.py](analyze.py) creates one nonnegative integer count for every possible killer and subset of teammates assisting. The sum for each killer must equal their kills. The sum for every assisting player must equal their assists. Minimize and maximize the number of events meeting the threshold using [SciPy MILP](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html). The script checks feasible integer solutions against the input. For the second League run, the number of empty assist sets per killer is also fixed. Each assignment maps to such counts and the counts expand back to an unordered credit table. Thus the bounds are sharp for the model. They impose no spatial or temporal constraints. The two teams' tables are independent conditional on totals because victims can be assigned to opposing kills to match deaths.

**Independent arithmetic check.** With K kills, A assists and q equal to half the roster rounded down, m majority kills require at least mq assists. To test a proposed small m, the remaining K − m kills can hold at most q(K − m) credits. The m majority kills can hold at most the sum over players of min(m, individual credits), and at most m plus the sum of min(m, individual assists). Use the smaller cap. If the combined capacity is below K + A, that m is impossible. For these 16 team rows the two checks match both endpoints of the base model. They need not be tight in other samples.

**Checks and limitations.** [Tests](test_study.py) compare the output with the stored results, exhaust a small three-player case and reject invalid records. The input assumes distinct credits per kill and no unmatched deaths in this sample. A new dataset with executions, substitutions or different credit rules requires reconciliation before inclusion. Recheck sources on correction or before extending to a new patch. No claim about today's optimal play follows from historical totals.
