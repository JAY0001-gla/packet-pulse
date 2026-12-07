# Part 29 — Whole-product experience

Restored Part 28 and verified its SHA-256 manifest. Existing 41 source modules remain byte-identical; changes are limited to app integration, shared experience UI, the Cloud Foundry presentation renderer, stylesheet, HTML shell and build/test/docs. Protocol engines are unchanged.

## Implemented
- Searchable grouped atlas of 23 workspaces, keyboard Ctrl/Cmd+K, favorite and recent workspaces, active navigation state, mobile scrollable quick navigation.
- Canvas focus toggle for 21 instrument-based workspaces; hides the two side panels temporarily, preserves the live stage and global playback, restores controls when toggled or changing labs.
- Mission Control guided-learning entry point, visual hierarchy, discipline accent colors and stage backgrounds, consistent focus states, responsive navigation, native modal and keyboard-accessible selectable topology objects where supported.
- System/full/reduced motion preference; reduced motion disables decorative CSS animations and decreases presentation refresh frequency without changing virtual time. Avoid extra topology SVG replacement when no frames are in flight; avoid unchanged Mission Control DOM writes.
- Save a validated configuration locally, restore into a freshly constructed simulation, JSON export and validated import, delete local save. Imports/restore reject active traffic or unfinished learning missions. Saved scope is existing architecture topology and supported firewall configuration; not every transient state or lab configuration. File limit 2 MB. No backend.
- Cloud Foundry now updates dynamic sections while retaining control forms during non-forced playback refresh. Fixes a click-stability regression seen during parallel testing.

## Evidence
- Part 28 engine tests: 589/589, all unchanged protocol engines. Logs in `part29-engine.txt`.
- 25 inherited browser suites: 885 checks passed; final parallel run had one Cloud Foundry click-timeout, corrected and targeted rerun passed 29/29. Other suites passed before this targeted UI correction. `part29-final-regression/` holds logs including initial failure separately.
- New feature browser suite 35/35; canvas focus and keyboard audit 22/22. Final two suites rerun after focus restoration guard.
- 23 workspaces x 3 viewport sizes (1440x900, 768x1024, 390x844): 69 layout-width checks, 0 document-wide horizontal overflows in updated audit, versus one 2px overflow on original tablet Mission Control. Some tables still have intentional internal horizontal scrolling. Actual before and after desktop/mobile screenshots in `part29-audit/`.
- Native origin navigation was attempted in Chromium but blocked by administrator policy; storage bridge verifies serialization and initialization, not actual native HTTPS persistence. Native localStorage and the original secure-context Web Crypto check remain release-stage tasks. No external HTTP requests observed in the new feature suite.

## Reproduce
`python build.py`; `node --test tests/*.test.mjs`; `python tests/experience-browser.py`; `python tests/experience-focus-audit.py`; `python tests/experience-audit.py after`. For baseline comparison: `python tests/experience-audit.py before /path/to/part28/standalone.html`. Tests use Playwright Chromium installed at /usr/bin/chromium.

## Boundaries
This is a shared experience refinement, not a ground-up visual redesign of all existing laboratory submodes. The audit covers all 23 top-level workspaces at the listed sizes, not every possible state at every breakpoint. Keyboard improvements do not constitute a WCAG certification; complex SVGs and individual controls still need a full accessibility audit. No benchmark of FPS or large-network scaling was performed; performance changes reduce particular DOM updates, not a quantified overall speedup. Prior protocol limitations persist. Part 30 should focus on clean release packaging, actual hosted storage/crypto validation, broader accessibility and performance review, deployment and release documentation.
