# Deploy Packet Pulse v1.0

## GitHub
1. Extract the release ZIP. Open the extracted folder containing `index.html`, `src/`, `assets/`, `package.json`, `vercel.json`, `scripts/` and `README.md`.
2. Create a GitHub repository named `packet-pulse` (public if you intend to launch publicly). Leave initialization options unchecked for an empty repository.
3. Choose **uploading an existing file** or Add file > Upload files, then drag the extracted contents (not the ZIP) into the repository. Commit to `main`. If using Git, use the commands below from the extracted root instead. GitHub Desktop is another option.

```sh
git init -b main
git add .
git commit -m "Release Packet Pulse v1.0"
git remote add origin https://github.com/YOUR-USERNAME/packet-pulse.git
git push -u origin main
```

Replace YOUR-USERNAME with your real GitHub username. Do not commit tokens, environment files or local browser records.

## Vercel
1. Sign in at https://vercel.com/ and choose Add New > Project. Import your GitHub repository.
2. Root directory: the repository root (the directory containing `vercel.json`). Framework Preset: Other. Build Command: `npm run build`. Output Directory: `dist`. Install Command: empty (no dependencies). The supplied `vercel.json` sets these values.
3. No environment variables are required for runtime. Deploy. Check the real production domain assigned to your project.
4. In project Settings > Environment Variables, set `SITE_URL` to the actual preferred HTTPS origin (no path), e.g. `https://YOUR-ACTUAL-PROJECT.vercel.app`. Select Production and optionally Preview. Redeploy. The build can also use `VERCEL_PROJECT_PRODUCTION_URL` when available, but explicit `SITE_URL` is preferred for a confirmed canonical domain. Preview builds emit noindex and disallow crawling. The build omits sitemap and canonical if no origin is known rather than pointing at an unverified domain.
5. Open the deployed URL and check `/robots.txt`, `/sitemap.xml` and the page source. They should refer to the same production origin. Use that URL in your GitHub About section and social posts. Submit the sitemap in Google Search Console after verifying the actual site; indexing is not guaranteed.

## Post-deployment smoke test (required before calling hosted release fully verified)
- On desktop and mobile, open Lab atlas, run a routed ping, inspect packet bytes and complete one guided mission.
- Project > Save; refresh, restore and confirm the configuration. Save a favorite and learning progress; refresh and verify both persist. Test export/import; never import unknown files without inspection.
- Defense > Encrypted Relay: send a synthetic message, decrypt it, then repeat with tampering enabled and confirm rejection. The deployment must be HTTPS. No cryptographic substitute should be used on the live site.
- In DevTools, check Console for errors and Network for requests. Only same-origin static assets should be loaded; no app telemetry. Verify security headers and correct JavaScript MIME type. Hosting infrastructure may have its own request logs.
- Review SEO metadata and social preview with the actual production origin. Check the deployment logs. Do not enable optional analytics unless deliberately desired and disclosed.

If a future deployment fails, check Root Directory and Output Directory first; no Vite/Next.js install is required. Use Vercel's deployment dashboard to roll back a broken release if necessary.

Official references: https://vercel.com/docs/builds/configure-a-build ; https://vercel.com/docs/project-configuration/vercel-json ; https://vercel.com/docs/environment-variables/system-environment-variables
