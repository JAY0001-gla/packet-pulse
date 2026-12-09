# Packet Pulse — by Jay Sharma

**See the invisible.** Build a network. Send a packet. Follow every layer.

Packet Pulse is a browser-based interactive computer networking laboratory by **Jay Sharma**. The Unified Neon Edition combines a shared, deterministic virtual networking engine with cinematic visual instruments and guided learning. It is designed for students, educators and curious network engineers. No backend, account, paid dependency or external API is required by the application.

**[Launch Packet Pulse](https://packet-pulse-psi.vercel.app/)** · **[Project overview](https://packet-pulse-psi.vercel.app/about.html)** · **[Jay Sharma — GitHub profile](https://github.com/JAY0001-gla)**

![Packet Pulse Mission Control](docs/screenshots/mission-control.png)

## Explore

- Build custom networks with hosts, switches, routers, links and VLANs; observe switching, spanning tree, ARP/NDP, routing and packet capture.
- Experiment with physical signals, line coding, modulation, multiplexing, CRC, Hamming, medium access and reliable transmission.
- Trace UDP, TCP, congestion control, DNS, DHCP, NAT, virtual HTTP applications and wireless communication.
- Explore cellular/satellite/fiber links, backbone/BGP, data centers, SDN/VXLAN, IoT, security and network operations.
- Configure virtual devices in Command Deck and follow everyday internet journeys in Behind the Screen. Privacy exercises use synthetic data.
- Learn through 40 guided practical missions, six curriculum paths, knowledge checks, bookmarks and local achievements.

Use **Lab atlas** (Ctrl/Cmd+K) to discover 23 workspaces. **Focus** enlarges the main instrument in supported labs. **Project** saves or exports supported configurations; learning records are separate. **Reset** restores the guided campus preset; a blank topology can be created in Network Workbench.

## Run locally

Requires Node.js 20+ for the release build and tests; Python 3 is needed only for the optional local HTTP server and standalone bundle regeneration. There are no npm package dependencies.

```sh
npm run build
python -m http.server 8080 --directory dist
```

Open `http://localhost:8080`. The browser may treat localhost as a secure context; deployed HTTPS is recommended for the native Web Crypto demonstration. For a convenient single-file offline version, open `standalone.html`; some browser security/storage features may be unavailable on a file URL. Rebuild it with `python build.py` after changing source.

## Deploy to Vercel

Import this repository using the Other framework preset. `vercel.json` supplies the build command (`npm run build`) and output directory (`dist`). No install step is needed. The optional `SITE_URL` build environment variable must be your actual bare HTTPS production origin, for canonical metadata, social image URLs, sitemap and robots.txt. If unset, Vercel's production domain environment variable is used when available. See [deployment instructions](docs/DEPLOYMENT.md).

## Verify and develop

See the [changelog](CHANGELOG.md) and [security reporting guidance](SECURITY.md). `SHA256SUMS.txt` records the original v1.0 distribution archive, not subsequent repository changes.

```sh
npm test
node scripts/benchmark.mjs
python build.py
```

Browser tests use Python Playwright and Chromium; see [release verification](docs/PART30.md). The protocol engines live in `src/*.mjs`, presentation modules in `src/*-ui.mjs`, and styling in `src/style.css`. `scripts/release.mjs` copies only the web entry point, source modules and assets to `dist/`; documentation, test files and development history are not deployed.

## Privacy and limitations

The application does not transmit real user data, read browser history, contact external services, or use analytics. Project and learning records can be stored in the browser or exported locally. Hosting providers may separately process ordinary HTTP request logs. The virtual network is an educational model, not a production network emulator; see [model boundaries](docs/PROTOCOL_LIMITATIONS.md). Secure-context browser encryption and native persistence still require a deployed smoke test.

## Attribution and licensing

Project credit: **[Jay Sharma](https://github.com/JAY0001-gla)**. This release includes a project licensing notice, not a grant of an open-source license. See [LICENSE.md](LICENSE.md). The owner should decide and confirm licensing before inviting reuse.

## Related educational projects by Jay Sharma

- **[Kernel Pulse](https://kernel-pulse-omega.vercel.app/)** — Interactive operating system simulator. [Source repository](https://github.com/JAY0001-gla/kernel-pulse).
- **[PhisPlay](https://phisplay.vercel.app/)** — Interactive cyber-awareness experiences. [Source repository](https://github.com/JAY0001-gla/PHISPLAY).
