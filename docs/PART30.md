# Part 30 — Production release candidate v1.0

## Changes
Part 29's 788-file manifest verified. All existing protocol/learning engine modules unchanged. Release changes: metadata, author credit, favicon, 1200×630 social image from actual Mission Control screenshot, production-domain-driven sitemap/robots/canonical, static build, Vercel configuration/security headers, and cancelable animation loops in the global player, Packet Analyzer and Foundations. Inactive or paused instruments no longer perpetually schedule requestAnimationFrame. An initial release test detected the two extra loops; the final test passed. No runtime npm dependencies. No backend or external APIs. No deployment performed.

## Verification
- 589 existing Node tests + five new release-build tests = 594 passed on the final source.
- 27 browser regression suites, 942 checks passed after the global animation-loop change; after the final Analyzer and Foundations loop changes, targeted Analyzer (44), Foundations (31) and Experience (35) suites passed again. These reruns are not double-counted.
- New release browser audit: 33 checks passed under a restrictive standalone meta CSP adapted with an exact hash for the inline bundle. Actual simulated ping, idle/paused animation scheduling, blank network navigation, atlas, mobile width and no external HTTP requests were verified. This is not equivalent to testing actual HTTP response headers on the hosted site.
- Layout audit: 69 checks (23 workspaces × 1440×900, 768×1024, 390×844), no document-wide overflow or browser exceptions. The audit was run before the two final scan-loop scheduling fixes; those changes did not alter layout. Some controls intentionally scroll internally.
- Local Node benchmark: 48 devices, 47 links, 100/100 cross-switch pings replied; setup and execution times, heap sample and bounded history counters in `verification/benchmark.json`. This is a single local run, not a browser FPS or sustained-memory benchmark.
- Browser navigation to localhost failed with ERR_BLOCKED_BY_ADMINISTRATOR. Previous native storage substitutes and AES-GCM Node/bridge tests remain the available evidence; run the live HTTPS smoke test in DEPLOYMENT.md. A comprehensive independent penetration test, cross-browser/WCAG audit and final native Vercel test have not been performed.

## Test commands
`npm test` and `node scripts/benchmark.mjs` (Node 20+). `python build.py` regenerates standalone.html. Browser development dependencies are Python Playwright, Chromium and cryptography (test-only AES-GCM bridge). Install those locally as needed; browser test scripts expect Chromium at `/usr/bin/chromium` unless otherwise specified. Run `python tests/release-browser.py`, `python tests/experience-audit.py release`, or individual `tests/*browser.py` scripts. The inherited tests use standalone HTML and may generate screenshots outside the project folder. No paid service is required.

The distribution excludes earlier ZIPs, stale logs and duplicated screenshots; retained historical stage documentation is for context only. Release counts do not imply every possible protocol state or UI combination has been verified.
