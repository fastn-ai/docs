// Helpers for the GitBook-style sidebar and breadcrumb, over Starlight's sidebar entries.
// The converter gives every GitBook page that has children a group whose first link is
// "Overview" (the page itself). GitBook shows that page as the group's own label.

type Link = { type: 'link'; label: string; href: string; isCurrent: boolean };
type Group = { type: 'group'; label: string; entries: Entry[]; collapsed: boolean };
export type Entry = Link | Group;

export const OVERVIEW = 'Overview';

/** The page a group stands for, if it has one. */
export function overview(group: Group): Link | undefined {
	const first = group.entries[0];
	return first?.type === 'link' && first.label === OVERVIEW ? first : undefined;
}

/** A group's children without its own page. */
export function children(group: Group): Entry[] {
	return overview(group) ? group.entries.slice(1) : group.entries;
}

/** The first page under an entry. */
export function firstHref(entry: Entry): string | undefined {
	if (entry.type === 'link') return entry.href;
	for (const e of entry.entries) {
		const h = firstHref(e);
		if (h) return h;
	}
}

/**
 * Starlight's sidebar with `isCurrent` worked out from the page path. Starlight misses the
 * home page under build.format "file", so match the path ourselves as well.
 */
/** Starlight writes links as /page.html and /index.html under build.format "file". */
const norm = (h: string) => h.replace(/\.html(?=#|$)/, '').replace(/^\/index(?=#|$)/, '/').replace(/(.)\/$/, '$1');

export function withCurrent(entries: Entry[], id: string): Entry[] {
	const here = id === '' || id === 'index' ? '/' : `/${id.replace(/\/index$/, '')}`;
	return entries.map((e) =>
		e.type === 'link'
			? { ...e, href: norm(e.href), isCurrent: e.isCurrent || norm(e.href) === here }
			: { ...e, entries: withCurrent(e.entries, id) },
	);
}

export function hasCurrent(entry: Entry): boolean {
	return entry.type === 'link' ? entry.isCurrent : entry.entries.some(hasCurrent);
}

/** The current page's heading, as on docs.fastn.ai: its sidebar name, or its group's for an Overview. */
export function heading(entries: Entry[], group?: Group): string | undefined {
	for (const e of entries) {
		if (e.type === 'group') {
			const found = heading(e.entries, e);
			if (found) return found;
		} else if (e.isCurrent) {
			return e.label === OVERVIEW && group ? group.label : e.label;
		}
	}
}

/** The groups above the current page, outermost first, for the breadcrumb. */
export function trail(entries: Entry[]): { label: string; href?: string }[] {
	const walk = (list: Entry[], path: Group[]): Group[] | null => {
		for (const e of list) {
			if (e.type === 'link') {
				if (e.isCurrent) return path;
			} else {
				const found = walk(e.entries, [...path, e]);
				if (found) {
					// A group's Overview page is the group itself: it is not its own parent.
					const own = overview(e);
					return own?.isCurrent && found.length === path.length + 1 ? path : found;
				}
			}
		}
		return null;
	};
	return (walk(entries, []) ?? []).map((g, i) => ({
		label: g.label,
		href: i === 0 ? firstHref(g) : (overview(g)?.href ?? firstHref(g)),
	}));
}
