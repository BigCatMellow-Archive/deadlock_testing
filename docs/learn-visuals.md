# Learn visual examples

The Learn handbook uses the game minimap for geography and named minimap hero icons for tactical situations. Hero icons have black silhouette outlines, with no circular frames. Labels identify teams and heroes; only Kelvin changes lanes in the twelve-player rotation example.

All 24 instructional lessons have a worked example inserted after the relevant source heading. These examples use the existing game-data records for item and ability names, effects and artwork. Numerical examples are explicitly illustrative. Hero positions on the minimap illustrate a decision, rather than prescribe a route or report a live match.

| Lessons | Visual teaching content |
| --- | --- |
| Fundamentals 1–4 | Resource lead, actual battlefield, safe farming versus a chase, wave clearing before rotation |
| Fundamentals 5–8 | Twelve-player before/after rotation, gank approach, hero responsibilities, item choices, kiting and ability interactions |
| Fundamentals 9–13 | Escort responsibilities, map awareness, converting a won fight, recovering safely, reassessing a plan |
| Fundamentals practice | A named-hero sequence of farming, rotation and protection exercises |
| Advanced 1–4 | Farm priority, secured and haunted souls, efficient farming route, purchase timing |
| Advanced 5–7 | Strong and weak sides, creating space, cross-map and split-push groups, resetting, peeling, ability recovery |
| Advanced 8–10 | Counterbuy examples, catching an isolated opponent, choosing an objective over a chase |
| Reference terminology | Native stat and status glyphs beside relevant terms; definitions stay searchable |
| Reference communications | Named teammates making actionable calls |
| Reference quiz | Map positions for Question 3 and a protection scenario for Question 8; answer key stays hidden until requested |
| Reference sources | Source and limitation text stays readable without decorative images |

## Sources and maintenance

`src/features/learn-content.js` retains the supplied source texts. `src/features/learn-handbook.js` provides the renderer, diagrams and worked examples. Existing fourteen source diagrams remain available; the battlefield diagram now shows the game minimap.

The minimap source, permissions and integrity record are in `docs/art-resource-inventory.md` and `docs/wiki/art/game/manifest.json`. The lane geometry snapshot is in `docs/wiki/art/game/learn/map-snapshot.json`. If the map changes, update the image and lane paths together. Current objective markers remain the responsibility of the in-game map; the handbook does not invent fixed locations for changing objectives.

Both distributions use the verified image registry, including the minimap. Artwork-off mode retains the text, hero labels and explanatory paths. No live data requests are added.
