// Runs after `astro build`. Writes into dist/:
//   <page>.md       plain Markdown of every page (GitBook served these too)
//   llms.txt        index of every page for AI tools, in sidebar order
//   llms-full.txt   every page's Markdown in one file
//   ask-index.json  page sections the "Ask AI" Worker retrieves from
//   .assetsignore   every image no page uses, so Cloudflare never uploads it
import { readFileSync, writeFileSync, mkdirSync, readdirSync, statSync, lstatSync, rmSync, symlinkSync, existsSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { parse } from 'yaml';

const SITE = join(dirname(fileURLToPath(import.meta.url)), '..');
const DOCS = join(SITE, 'src/content/docs');
const DIST = join(SITE, 'dist');
const ORIGIN = 'https://docs.fastn.ai';
const MAX_CHARS = 2400;

function walk(dir) {
	return readdirSync(dir).flatMap((f) => {
		const p = join(dir, f);
		return statSync(p).isDirectory() ? walk(p) : p.endsWith('.md') ? [p] : [];
	});
}

const pages = walk(DOCS).map((file) => {
	const rel = relative(DOCS, file).replaceAll('\\', '/').slice(0, -3);
	const raw = readFileSync(file, 'utf8');
	const m = raw.match(/^---\n([\s\S]*?)\n---\n?/);
	const fm = m ? parse(m[1]) ?? {} : {};
	const body = m ? raw.slice(m[0].length) : raw;
	const url = rel === 'index' ? '/' : '/' + rel;
	return { url, title: fm.title ?? rel, description: fm.description ?? '', body: body.trim() };
});
const byUrl = new Map(pages.map((p) => [p.url, p]));

// Markdown as an AI tool wants it: links absolute, our wrapper HTML gone.
function toMarkdown(p) {
	const body = p.body
		.replace(/^<div class="gb-[a-z-]+"[^>]*>\s*$|^<\/div>\s*$/gm, '')
		.replace(/\]\((\/[^)\s]*)\)/g, (_, u) => `](${ORIGIN}${u})`)
		.replace(/\n{3,}/g, '\n\n');
	return `# ${p.title}\n\n${p.description ? `> ${p.description}\n\n` : ''}${body}\n`;
}
const mdUrl = (url) => (url === '/' ? '/index.md' : `${url}.md`);

for (const p of pages) {
	const out = join(DIST, mdUrl(p.url));
	mkdirSync(dirname(out), { recursive: true });
	writeFileSync(out, toMarkdown(p));
}

// llms.txt: sidebar order first (with section headings), then pages left out of the sidebar.
const sidebar = JSON.parse(readFileSync(join(SITE, 'src/sidebar.json'), 'utf8'));
const listed = new Set();
const lines = ['# Fastn', '', '> Fastn is an embedded integration platform for B2B SaaS. Every page below is also available as Markdown at the linked .md URL.', ''];
const entry = (p) => `- [${p.title}](${ORIGIN}${mdUrl(p.url)})${p.description ? `: ${p.description}` : ''}`;
function items(list) {
	for (const it of list) {
		if (it.link && byUrl.has(it.link) && !listed.has(it.link)) {
			listed.add(it.link);
			lines.push(entry(byUrl.get(it.link)));
		}
		if (it.items) items(it.items);
	}
}
for (const group of sidebar) {
	lines.push(`## ${group.label}`, '');
	items(group.items ?? [group]);
	lines.push('');
}
const rest = pages.filter((p) => !listed.has(p.url)).sort((a, b) => a.url.localeCompare(b.url));
if (rest.length) {
	lines.push('## More pages', '');
	rest.forEach((p) => lines.push(entry(p)));
}
writeFileSync(join(DIST, 'llms.txt'), lines.join('\n') + '\n');

const ordered = [...listed].map((u) => byUrl.get(u)).concat(rest);
writeFileSync(join(DIST, 'llms-full.txt'), ordered.map(toMarkdown).join('\n---\n\n'));

// ask-index.json: one entry per ##/### section.
const slug = (h) =>
	h
		.replace(/<[^>]+>/g, '')
		.trim()
		.toLowerCase()
		.replace(/[^\p{L}\p{N}\- ]/gu, '')
		.replace(/\s/g, '-');
const decode = (s) =>
	s.replace(/&(amp|lt|gt|quot|#39);/g, (m) => ({ '&amp;': '&', '&lt;': '<', '&gt;': '>', '&quot;': '"', '&#39;': "'" })[m]);
const plain = (md) =>
	decode(
		md
			.replace(/<(td|th)[^>]*>/g, ' | ')
			.replace(/<\/tr>/g, '\n')
			.replace(/<[^>]+>/g, ' ')
			.replace(/!\[[^\]]*\]\([^)]*\)/g, '')
			.replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
			.replace(/^:::\w*\s*$/gm, ''),
	)
		.replace(/[ \t]+/g, ' ')
		.replace(/\n{2,}/g, '\n')
		.trim();

const chunks = [];
for (const p of pages) {
	const parts = p.body.split(/^(#{2,3}) (.+)$/m);
	const sections = [['', parts[0]]];
	for (let i = 1; i < parts.length - 1; i += 3) sections.push([parts[i + 1].trim(), parts[i + 2]]);
	for (const [heading, raw] of sections) {
		let x = plain(raw);
		if (!heading && p.description) x = `${p.description}\n${x}`;
		if (x.length < 40) continue;
		chunks.push({
			u: p.url + (heading ? `#${slug(heading)}` : ''),
			t: p.title,
			h: heading.replace(/<[^>]+>/g, '').trim(),
			x: x.slice(0, MAX_CHARS),
		});
	}
}
writeFileSync(join(DIST, 'ask-index.json'), JSON.stringify(chunks));

// page-slugs.json: last URL segment -> page, for segments only one page has. The
// Worker uses it like GitBook does: /fastn-connect goes to the page ending in it.
const seen = new Map();
for (const p of pages) {
	const last = p.url.split('/').pop();
	if (last) seen.set(last, seen.has(last) ? null : p.url);
}
writeFileSync(join(DIST, 'page-slugs.json'), JSON.stringify(Object.fromEntries([...seen].filter(([, u]) => u))));

console.log(`postbuild: ${pages.length} .md pages, llms.txt ${lines.length} lines, ask-index ${chunks.length} sections`);

// .assetsignore: the GitBook assets folder holds files no page links to, among
// them 19 old screen recordings over Cloudflare's 25 MiB per-file limit.
const used = new Set();
for (const f of walk(DIST).concat(htmlFiles(DIST))) {
	for (const m of readFileSync(f, 'utf8').matchAll(/\/assets\/([^"'()\s<>]+)/g)) {
		try {
			used.add(decodeURIComponent(m[1].replace(/&amp;/g, '&')));
		} catch {
			used.add(m[1]);
		}
	}
}
function htmlFiles(dir) {
	return readdirSync(dir).flatMap((f) => {
		const p = join(dir, f);
		if (f === 'assets' || f === '_astro' || f === 'pagefind') return [];
		return statSync(p).isDirectory() ? htmlFiles(p) : p.endsWith('.html') ? [p] : [];
	});
}
function allAssets(dir, base = '') {
	return readdirSync(dir).flatMap((f) => {
		const p = join(dir, f);
		const rel = base ? `${base}/${f}` : f;
		return statSync(p).isDirectory() ? allAssets(p, rel) : [rel];
	});
}
const assetsDir = join(DIST, 'assets');
const every = existsSync(assetsDir) ? allAssets(assetsDir) : [];
const unused = every.filter((a) => !used.has(a));
const esc = (s) => s.replace(/([\\*?\[\]!#])/g, '\\$1');
const ignore = ['.assetsignore', ...unused.map((a) => `/assets/${esc(a)}`)].join('\n') + '\n';
writeFileSync(join(DIST, '.assetsignore'), ignore);
// Also seed the next build: Astro copies public/ first, so a running `wrangler dev` never
// sees dist/assets without the ignore list (it stops on the first file over 25 MiB).
writeFileSync(join(SITE, 'public/.assetsignore'), ignore);
console.log(`postbuild: ${every.length - unused.length} of ${every.length} assets used; the rest are in .assetsignore`);

// Local builds: link dist/assets to the source folder rather than keep a 1.4 GB copy.
if (process.env.LINK_ASSETS === '1' && existsSync(assetsDir) && !lstatSync(assetsDir).isSymbolicLink()) {
	rmSync(assetsDir, { recursive: true });
	symlinkSync('../../.gitbook/assets', assetsDir);
	console.log('postbuild: dist/assets now links to ../../.gitbook/assets');
}
