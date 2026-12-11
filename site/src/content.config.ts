import { defineCollection, z } from 'astro:content';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

export const collections = {
	docs: defineCollection({
		loader: docsLoader(),
		schema: docsSchema({
			extend: z.object({
				// Page is published but left out of the sidebar (GitBook "hidden").
				hidden: z.boolean().optional(),
				// GitBook's layout hid the description under the title.
				hideDescription: z.boolean().optional(),
				// The GitBook source file this page was converted from.
				gitbook: z.string().optional(),
			}),
		}),
	}),
};
