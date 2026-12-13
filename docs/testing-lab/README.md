# Deadlock Testing Lab

## Purpose and baseline

This fork is the experimental companion, not the production release. Upstream [BigCatMellow/deadlock](https://github.com/BigCatMellow/deadlock) remains authoritative for stable functionality and production releases. The initial unmodified app baseline is [2317294](https://github.com/BigCatMellow/deadlock/commit/2317294362a2f80213a8a51936077dd9c977d2e2); this fork started with the same commit/tree. Compare experiments against this pinned revision or a deliberately chosen newer baseline, not an unrecorded moving target. The lab main branch holds the shared testing foundation; use `experiment/<short-name>` branches for materially different alternatives. Use the actual game artwork, local data and existing tests. Explore novel visual directions without assuming the existing DOM or styling is mandatory. Preserve the owner's acceptance criterion: **If the player has to stop paying attention to the game to understand the companion, the interface has failed.**

## Start here

- [Design research archive](../design-research/2026-12-13/README.md): both full report texts, synthesis, companion review, Design Bible application and test plan. Imported from upstream [PR #141](https://github.com/BigCatMellow/deadlock/pull/141), commit 156e512abfdfd3bca26b5a3e0e1c1f951367b1ea, without depending on its merge. The screenshot gallery is not included because its original artifact was unavailable.
- [Experiment records](experiments/README.md): lightweight evidence and decisions.
- [AGENTS.md](../../AGENTS.md): inherited authority, ownership and constraints.

## Working method

1. Recover the current fork revision and relevant research. State the task and what would demonstrate improvement.
2. Choose the smallest useful experiment; use isolated branches or independent prototypes for competing compositions. Record the baseline, real data fixture, user job and proposed change. Research is advisory, including the AI Design Bible.
3. Build the real app and inspect rendered output with actual assets. Capture desktop/phone and difficult states. Compare with incumbent; use objective task results and human design judgment. Keep accessibility, no tracking, offline fallback, theme/art controls and reduced motion.
4. Keep review records under this folder, including rejected concepts and why. Test actual behavior, not just screenshots. Retain inherited tests; if a test encodes an intentional old visual choice, explain and review any replacement rather than silently weakening it.
5. Select improvements on merit. Promotion to the production repository is a separate owner-approved task. Transfer selected source changes, not the whole experimental fork; reconcile upstream and regenerate both builds, review independently as required. Never merge lab setup changes, lab-specific guards or lab workflows into production.

## Local preview

Run from the root of this fork:

```sh
python tests/build.py
```

```sh
python tests/check.py
```

Open `dist/Deadlock_Companion.html` locally or serve the repo root to inspect `dist/web/`.

```sh
python -m http.server 8000
```

Then open http://localhost:8000/dist/web/ . Use a separate browser profile or isolated origin for lab testing so experimental storage does not overwrite personal production settings.

For browser checks, install Playwright and its browsers in a suitable local environment:

```sh
python -m pip install playwright
```

```sh
python -m playwright install chromium firefox
```

```sh
python tests/browser_check.py
```

```sh
python tests/web_build_check.py
```

```sh
python tests/lab_capture.py
```

The capture script takes real viewport screenshots in Chromium and Firefox, desktop and mobile-sized viewports, from the built offline app with external requests blocked and reduced motion. It writes a manifest and PNGs to `test-artifacts/lab-preview/`. This is baseline visual evidence, not a full accessibility or usability test. Rerun the existing feature checks and add experiment-specific checks as needed.

## Fork-only preview workflow

The manual [Lab preview workflow](../../.github/workflows/lab-preview.yml) rebuilds, checks and captures a chosen fork branch, then uploads downloadable app builds and screenshots to Actions artifacts. It does not commit, deploy, publish Pages, push to upstream, or use production credentials. Run it only when authorized within available Actions usage. Inherited workflows with write jobs are repository-guarded to upstream; do not remove those guards. GitHub may require the owner to enable Actions for a fork. The owner requested direct browser access to the lab. The separate [Pages workflow](../../.github/workflows/lab-pages.yml) publishes only the rebuilt companion from lab main to [the testing site](https://bigcatmellow-archive.github.io/deadlock_testing/). Enable GitHub Pages with GitHub Actions as its source if it is not already enabled. This does not change production or publish the research documentation. The site is an experimental preview; browser regression status is tracked separately. The inherited Wiki script rejects `--push` in this fork and targets only the fork's Wiki.

## Current state

Experimental overhaul: see [experiment record](experiments/2026-12-13-overhaul.md). The experiment branch triggers a fork-only preview build and uploads fresh artifacts; generated files checked into Git are the baseline until rebuilt. Runtime and independent visual review are required before any production promotion.

### Pages source and revision verification

**Use Settings → Pages → Source → GitHub Actions, not Deploy from a branch.** Branch-based Pages jobs serve the checked-in dist files, which are baseline builds in this fork. A successful custom deployment alone is insufficient: competing branch deployments can overwrite it. On 2026-12-13 the owner observed the old Quick Buy layout after the Dispatch deployment; Actions history showed separate successful branch-based Pages runs (including the experimental branch). The custom workflow now requires the correct publishing mode, emits build-info.json and verifies that public HTML matches the built revision and hash before reporting success. After switching the setting, manually run Publish testing lab browser preview on main. No production deployment is involved.
