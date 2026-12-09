# Editorial interface revision

The user's latest request replaces the earlier violet direction. The revision is implemented locally; no deployment was requested or performed.

## Colour and typography

- **Black & gold (default):** charcoal, warm ivory and brushed brass. Matte surfaces replace the purple glow.
- **Petrol & copper:** a restrained green-black background and copper accents.
- **Oxblood & parchment:** wine-black surfaces and warm paper/brass tones.

All three directions have corresponding light themes. Choose a direction in the footer's **Appearance** section; it persists with theme preferences. Theme switching remains available in the header. The animation button was removed from the header; a reduced-motion checkbox remains under Appearance, and OS reduced-motion preference is respected.

Headings now use **Newsreader**, and body/controls use **Instrument Sans**. Both fonts are served from local WOFF2 files, with their SIL Open Font License texts bundled in static/fonts. Source projects: [Newsreader](https://github.com/productiontype/Newsreader), [Instrument Sans](https://github.com/Instrument/instrument-sans). There is no runtime Google Fonts request.

## Navigation and copy

The header contains the wordmark/home link, three product modules and the theme control. Request/Decisions/Brief are contextual steps inside BriefReady. History and help remain reachable in the footer. Browser back/forward, native modified-click links, existing routes and saved project data are retained.

Hero and module cards use short action-led copy. Common clarification questions have shorter visible wording; complete questions remain in accessible labels and copied client questions. Priority explanations, analysis-provider details, acceptance criteria and review guidance use disclosure controls. Consent to Google processing, non-billable defects, pending prices, and explicit agreement conditions remain visible where needed. Source evidence is retained separately and can still be inspected.

## Graph

The renderer retains deterministic dependency levels and adds curved SVG connections, staggered node reveal and flow animation on selected connections. Selection highlights a node and its neighbours, opens an evidence inspector and offers Review in brief. Clear selection/Escape restores the full view. Dragging, background panning, zoom, reset, status filtering and keyboard camera controls do not change underlying requirements.

A contained scrollable canvas keeps the map readable on small screens; it is not shrunk into illegible labels. The readable connection list remains available. All animation respects reduced-motion settings. The graph is a decision map, not a live process monitor or advanced downstream-impact engine.

## Verification

Final full suite: 130/130 passed (101 backend/configuration/scenario, 29 Chromium), no skips or errors. The standalone INR 46000 approval/reload smoke also passed. Details are in TEST_REPORT.md and TEST_CASE_RESULTS.md. New checks cover palette persistence, actual local font loading, three-module navigation, absence of the old animation button, graph selection/clear/keyboard camera and the review action. Existing financial, approval, storage, source and browser checks are retained.

During verification, a palette-control selector also matched the HTML root and reset checkbox state during event bubbling; it was restricted to actual palette buttons. Scroll-aware mouse tests now target visible canvas coordinates, with the original movement assertions retained. Evidence tests target the evidence disclosure explicitly, since acceptance criteria now have their own disclosure. Workflow navigation tests follow the product group before selecting a contextual step.

No backend pricing or extraction algorithm changed during this design revision. The previous semantic-accuracy, independent-usability, hosted-operation and container-verification limitations remain. The three advanced Round 3 commitments remain reserved.

## Files

- static/editorial.css: colour directions, local font faces and editorial component styles.
- static/index.html, static/ui.js, static/preferences.js: simplified navigation, preferences and progressive disclosure.
- static/graph.js: animated interactive dependency map.
- static/app.js: compact presentation and graph evidence inspector; existing commercial logic retained.
- tests/test_browser.py: adapted interaction tests and two new regression cases.
- outputs/editorial-*.png (workspace): three palette captures plus dark/light/mobile graph captures.

Base primary/secondary text contrast was checked across all six palette/theme combinations; minimum secondary ratio 5.14:1. This is not a full accessibility audit.
