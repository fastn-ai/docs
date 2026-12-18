// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import sidebar from './src/sidebar.json' with { type: 'json' };

export default defineConfig({
	site: 'https://docs.fastn.ai',
	trailingSlash: 'never',
	build: { format: 'file' },
	// Keep straight quotes, as the source and docs.fastn.ai have them.
	markdown: { smartypants: false },
	// In `npm run dev`, Ask AI calls go to the Worker running under `wrangler dev`.
	vite: { server: { proxy: { '/api': 'http://localhost:8787' } } },
	integrations: [
		starlight({
			title: 'Fastn',
			favicon: '/favicon.png',
			description: 'Fastn is an embedded integration platform for B2B SaaS.',
			tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 3 },
			expressiveCode: {
				themes: ['github-dark-default'],
				// GitBook code blocks have no editor or terminal frame.
				defaultProps: { frame: 'none' },
				styleOverrides: {
					borderRadius: '12px',
					borderColor: 'rgb(50, 50, 53)',
					codeBackground: 'rgb(16, 16, 18)',
					codeFontFamily: "'JetBrains Mono Variable', 'JetBrains Mono', ui-monospace, monospace",
					codeFontSize: '0.875rem',
					codeLineHeight: '1.625',
					codePaddingBlock: '0.75rem',
					frames: {
						shadowColor: 'transparent',
						editorTabBarBackground: 'rgb(16, 16, 18)',
						editorActiveTabBackground: 'rgb(16, 16, 18)',
						editorActiveTabIndicatorTopColor: 'transparent',
						editorTabBarBorderBottomColor: 'rgb(50, 50, 53)',
						terminalTitlebarBackground: 'rgb(16, 16, 18)',
						terminalTitlebarBorderBottomColor: 'rgb(50, 50, 53)',
						terminalBackground: 'rgb(16, 16, 18)',
					},
				},
			},
			sidebar,
			customCss: ['./src/styles/custom.css'],
			components: {
				Header: './src/components/Header.astro',
				Sidebar: './src/components/Sidebar.astro',
				PageTitle: './src/components/PageTitle.astro',
				ThemeProvider: './src/components/ThemeProvider.astro',
				ThemeSelect: './src/components/ThemeSelect.astro',
				Footer: './src/components/Footer.astro',
				Search: './src/components/Search.astro',
				MarkdownContent: './src/components/MarkdownContent.astro',
			},
			pagination: true,
		}),
	],
});
