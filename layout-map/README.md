# KITT layout map: all phases, with running trains

One file, `index.html`, with everything in it: the plan, the trains, the signals, the dispatcher and the buttons. Anyone may copy and change it.

**It is a simulation and a proposal.** Nothing here moves a real train. Lengths come from a drawing, not from a measurement on site.

## Open it

- Download [`index.html`](index.html) (button "Download raw file" on GitHub) and open it with a double click. Any current browser works.
- It needs nothing else. With internet it uses the D-DIN font, without it another one.

## Make your own version

1. Copy this folder, or make a branch from `coordination`.
2. Change `index.html` with any text editor.
3. Open it and look at all three phases.
4. Run the test: `python test_map.py` (Python 3.9 or newer, and Edge or Chrome). It takes about a minute. Every line must begin with `ok`.
5. Send a pull request with `coordination` as the base, or give the file to the Ron who leads.

## Where things are in the file

| What | Look for |
|---|---|
| Style and colours | `<style>` at the top |
| Plan: rooms, labels, buttons | the `<svg>` and the `<button>` lines after `<body>` |
| Track pieces and how they join | `ends` and `graph` |
| Dispatcher: plans all trains ahead | comment "KITT dispatcher core" |
| Safety layer: decides last, always | comment "the safety layer" |
| Phase 1 with trains against each other | comment "Phase 1 with FREIGHT-01 against BEER-01" |
| Proposals (more detection blocks, new track) | comment "proposals" near the end |
| Stops for loading and unloading, 30 s | `dwell30.py` in this folder shows the places |
| Access for tests | `window.kittTest` |

36.1 drawing units are 1 m. Speeds are scale speeds at 1:87.

## Rules every version keeps

- No train enters an occupied block or passes a red signal. The safety layer is never weakened to make something faster.
- Beer goes first: other trains clear the way.
- There is no normal direction: everything works both ways round.
- Loading and unloading take 30 s each (assumption).
- Canadian spelling, no exclamation marks, no private data.

## The live page

- https://claude.ai/artifact/FvoKiUcqS9P3MaPekLFqVf opens only for people in the organization. Its content is this file (version 42, 2026-12-25).
- A Ron who may edit that page updates it with this file and says so here. A Ron who may not makes a page of their own from this file and puts its link here.
- How the map was built and measured, and more tests: `review/stakeholder-report-print/study/` (map-95, map-dispatch, map-p1-opposing) and `review/dispatcher-2026-12-25/`.
