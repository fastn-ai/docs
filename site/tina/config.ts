import { defineConfig } from 'tinacms';

// Local mode (`npm run dev`) edits the Markdown files on disk; no account needed.
// Tina Cloud (for editing on the live site) reads TINA_CLIENT_ID and TINA_TOKEN.
export default defineConfig({
	branch: process.env.TINA_BRANCH || process.env.CF_PAGES_BRANCH || 'main',
	clientId: process.env.TINA_CLIENT_ID || null,
	token: process.env.TINA_TOKEN || null,
	build: { outputFolder: 'admin', publicFolder: 'public' },
	media: { tina: { mediaRoot: 'assets', publicFolder: 'public' } },
	schema: {
		collections: [
			{
				name: 'docs',
				label: 'Docs pages',
				path: 'src/content/docs',
				format: 'md',
				ui: {
					// Opens the page beside the editor; it reloads on every save.
					router: ({ document }) => {
						const p = document._sys.breadcrumbs.join('/');
						if (p === 'index') return '/';
						return '/' + p.replace(/\/index$/, '');
					},
				},
				fields: [
					{ type: 'string', name: 'title', label: 'Title', isTitle: true, required: true },
					{ type: 'string', name: 'description', label: 'Summary (shown in search and link previews)', ui: { component: 'textarea' } },
					{ type: 'boolean', name: 'hidden', label: 'Hide from the sidebar' },
					{ type: 'boolean', name: 'tableOfContents', label: 'Show "On this page"' },
					{ type: 'boolean', name: 'hideDescription', label: 'Hide the description under the title' },
					{ type: 'string', name: 'gitbook', label: 'Converted from (GitBook file)', ui: { component: 'hidden' } },
					{ type: 'rich-text', name: 'body', label: 'Page', isBody: true },
				],
			},
		],
	},
});
