# Part 28 — Learning Universe / Master the Invisible

## Maintained baseline
The verified Part 27 Unified Neon archive was extracted and its SHA-256 manifest checked before changes. No original simulation engine file was changed. The integration edits are restricted to `index.html`, `src/app.mjs`, `src/style.css`, `build.py` and the generated `standalone.html`. New modules: `src/learning.mjs` and `src/learning-ui.mjs`. Earlier source-recovery limitations remain documented in the historical stage notes; this release is not a claim of complete original-source parity or standards conformance.

## Learning atlas
40 guided missions in six paths, sorted by path and difficulty (beginner, intermediate, advanced). Each includes a measurable objective, parameter choices, step instructions, contextual hint, result explanation and a knowledge check. Search, completion and bookmark filtering, recommendations (first incomplete mission in curriculum order), eight local achievements (first mission, six path achievements, full clearance), and a progress record with JSON import/export and explicit clear action are included.

- Signal Academy (8): line coding, CRC, SECDED, Shannon capacity, ARQ, modulation, multiplexing, shared-medium access.
- Network Architect (9): subnetting, MAC learning, VLAN routing isolation/recovery, STP, builder, capture, live NDP, routing failover and IPv4 fragmentation.
- Transport Engineer (4): UDP sockets, TCP byte recovery, Reno, receiver zero-window recovery.
- Internet Explorer (7): DNS, DHCP, PAT, HTTP, Wi-Fi roaming, orbital periods, long-distance WAN.
- Cloud & Infrastructure (7): CDN, backend balancing, BGP, VXLAN, MQTT, SDN controller, CoAP.
- Network Defender (5): ACL filtering, SNMP, CLI interface recovery, synthetic privacy, incident diagnosis and repair.

## Actual implementation and safeguards
A fresh mission explicitly resets the shared virtual network into its guided campus baseline; active progress is independent of the simulation reset. Each mission invokes the existing models or real shared engine methods rather than manufacturing successful results. Results are held until the relevant engine condition is reached, or the event queue drains. Failed parameter choices do not earn completion. Retry requires a fresh mission. Multi-step exercises preserve the same engine, including the exact TCP connection in the zero-window exercise. DHCP stops at acquisition instead of draining past lease expiry. Learning completion is recorded only after every step passes. Knowledge checks are independent and optional. Actual captured roots link to the Packet Analyzer if a matching record is still retained. The existing full labs are accessible for unstructured exploration. A return-to-mission control preserves an active exercise while navigating. A manual network reset invalidates active evidence but does not erase completed local learning history.

The interface features the existing local Neon illustration, a six-path atlas, mission cards, guided experiment, actual topology motion, calculated waveform, transport byte strips, logical AS path, service transactions, IoT/SDN and incident instruments. No decorative fake network metrics. Mathematical and logical models are distinguished from physical packet forwarding.

## Persistence
Uses normal `localStorage` under `packet-pulse-learning-v1`. If storage is unavailable, it explicitly falls back to session-only progress. Only learning record, evidence summaries, bookmark IDs, knowledge-check completion and local completion time are persisted. No real identity, account, tracking or network upload. Import is a user-managed/self-reported local record, not tamper-proof certification. Active simulation state is not serialized by Learning Universe. Export/import provides a portable backup. No backend, runtime packages or external APIs.

## Verification
- Final engine run: 589/589 tests = 505 inherited + 84 new (all 40 correct paths, 38 incorrect paths, 6 structural/state/record checks). Logs: `part28-engine.txt`, `part28-learning-engine.txt`.
- 23 inherited browser suites: 792 checks passed on the initial integrated build, before final learning-only refinements. Logs: `part28-regression/`, `part28-regression-status.txt`.
- Final new browser suites: 49 interaction checks + 44 curriculum walkthrough checks = 93. Every one of the 40 missions was driven through browser controls and all eight achievements verified. Logs: `part28-browser.txt`, `part28-curriculum-browser.txt`.
- 1,474 counted successful engine/browser checks across these runs. No external HTTP requests or page exceptions in final learning runs. Desktop/mobile width checked. The full prior engine and new browser suites were rerun after the final display fix.
- Native origin navigation (including file URLs) is blocked by the test browser sandbox. A test-only in-memory Storage substitute verified exact production persistence serialization and new-document restoration, and the actual no-storage fallback was exercised in the full curriculum browser sweep. Native origin-backed browser storage still needs a deployment smoke check.
- Earlier faults found and resolved: DHCP lease expiration when draining all events; invalid builder access VLAN now records failure instead of escaping validation; cloud scene no longer reads a pending payload before construction; step progression pauses playback and resets the choice. Fixed global clock display after manual learning drain.

## Limitations and Part 29 priorities
- Guided missions have bounded parameter choices, not arbitrary free-form grading in every lab. Full laboratories retain freeform controls. Completion evaluates work generated in the guided mission; simply performing a similar operation independently in another lab does not earn guided credit. The incident exercise is a known link fault; the existing NOC separately supports blind incident investigation.
- Many visual explanations are concise results or actual state instruments, not full interactive textbooks. The 40 exercises cover the maintained core curriculum, not every edge case of every real protocol.
- Local progress is not an authoritative grade or certificate. The user's local data and current virtual network are not stored remotely.
- Previously documented protocol simplifications remain. Complete cross-browser, deployed-origin persistence and whole-site usability audit remain for Part 29/30.
- Part 29: whole-product experience polish, consistent lab navigation, responsive design, accessibility, persistence, presentation and performance. Part 30: deployment and production verification.
