import {mkdirSync,rmSync,cpSync,readFileSync,writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';
const root=fileURLToPath(new URL('../',import.meta.url));
const out=resolve(root,'dist');
const raw=process.env.SITE_URL || (process.env.VERCEL_PROJECT_PRODUCTION_URL ? `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL}` : '');
let origin='';
if(raw){const u=new URL(raw);if(u.protocol!=='https:'||u.username||u.password||u.pathname!=='/'||u.search||u.hash)throw Error('SITE_URL must be a bare HTTPS production origin');origin=u.origin;}
const preview=process.env.VERCEL_ENV==='preview';
const head=origin?`<link rel="canonical" href="${origin}/"><meta property="og:url" content="${origin}/"><meta property="og:image" content="${origin}/assets/social-preview.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Packet Pulse Mission Control network simulator"><meta name="twitter:image" content="${origin}/assets/social-preview.jpg">`:'';
rmSync(out,{recursive:true,force:true});mkdirSync(out,{recursive:true});
for(const path of ['src','assets'])cpSync(resolve(root,path),resolve(out,path),{recursive:true});
let html=readFileSync(resolve(root,'index.html'),'utf8').replace('<!-- RELEASE_URL_METADATA -->',head+(preview?'<meta name="robots" content="noindex, nofollow">':''));
writeFileSync(resolve(out,'index.html'),html);
writeFileSync(resolve(out,'robots.txt'),preview?'User-agent: *\nDisallow: /\n':'User-agent: *\nAllow: /\n'+(origin?`Sitemap: ${origin}/sitemap.xml\n`:''));
if(origin)writeFileSync(resolve(out,'sitemap.xml'),`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>${origin}/</loc></url></urlset>\n`);
console.log(`Static release prepared: ${out}; canonical ${origin||'not set (set SITE_URL for production)'}`);
