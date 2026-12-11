# docs.fastn.ai on Cloudflare

The docs site built with Astro Starlight, edited with TinaCMS, served by a
Cloudflare Worker that also answers "Ask AI" questions with Workers AI.

Status: local test build, converted from the GitBook source at the repo root.
Nothing here is deployed.

## Run it

Use Node 22 (`export PATH=/opt/homebrew/opt/node@22/bin:$PATH` on this machine).

```bash
cd site
npm install

# Editing: the site with live reload, plus the TinaCMS editor.
npm run dev                 # site   http://localhost:4321
                            # editor http://localhost:4321/admin/index.html

# Production preview: the built site behind the real Worker, with Ask AI.
LINK_ASSETS=1 npm run build
npm run preview             # http://127.0.0.1:8787
```

Ask AI calls Workers AI on the Cloudflare account wrangler is logged in to
(`npx wrangler whoami`), even locally. With both commands running, Ask AI also
works on port 4321: the dev server forwards `/api` to the preview.

## How it is put together

| Path | What it is |
| --- | --- |
| `src/content/docs/` | The pages, one Markdown file per page. The file path is the URL. |
| `src/sidebar.json` | The navigation. |
| `public/_redirects` | Old URL to new URL, 301. Cloudflare reads it directly. |
| `tina/config.ts` | The TinaCMS editor: which fields a page has. |
| `src/components/` | Overrides of Starlight parts: Ask AI button and panel (`Search.astro`), image captions (`MarkdownContent.astro`), GitBook tabs and the editor link (`Footer.astro`), and the bridge that lets TinaCMS edit a page beside its preview (`TinaBridge.astro`). |
| `worker/index.ts` | The Worker: serves the site, answers `POST /api/ask`, and sends unknown URLs to the page with the same last segment, as GitBook did. |
| `scripts/convert.py` | One-off GitBook to Starlight conversion (pages, sidebar, redirects). Running it again overwrites converted pages, so stop using it once editing moves here. |
| `scripts/postbuild.mjs` | After the build: `.md` copy of every page, `llms.txt`, `llms-full.txt`, the Ask AI index, and `.assetsignore` for images no page uses. |

## Known gaps before go-live

- 15 guide pages put a code block or a table inside a numbered list. TinaCMS cannot open those in its visual editor; they stay editable as Markdown.
- In the editor, GitBook steps and tabs show as small HTML lines (`<div class="gb-step">`). They work; editors leave them alone.
- Editing on the live site needs Tina Cloud (`TINA_CLIENT_ID`, `TINA_TOKEN`) and a `tinacms build` step.
- Images still live in `../.gitbook/assets`. Move them into this folder, or to R2, at cutover.
- GitBook's docs MCP server (`/~gitbook/mcp`) has no replacement yet; `llms.txt` and the `.md` pages are.
