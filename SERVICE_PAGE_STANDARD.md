# Service Page Standard (Template Playbook)

Copy this file into any new site repo. Paste it (or `@SERVICE_PAGE_STANDARD.md`) when starting service pages from a theme/template. Do not re-negotiate these defaults unless the client explicitly overrides one item.

## Goal

Every single-service page must ship complete on first pass: same layout system, same section order, same interaction rules. No round-trips for gutter, hover, FAQ, or image fold tweaks.

## Tokens (map once per site)

| Token | Default | Notes |
| --- | --- | --- |
| `--svc-gutter` | `clamp(48px, 7vw, 96px)` | Horizontal pad for hero + all sections |
| `--svc-pad` | `clamp(48px, 7vw, 88px)` | Vertical section pad |
| `--svc-accent` | brand orange / primary CTA | Labels, accents, fills, icons |
| `--svc-ink` | near-black | Body / default link text |
| Dog-ear clip | `polygon(0 0, calc(100% - 56px) 0, 100% 56px, 100% 100%, 0 100%)` | Overview / FAQ / form media |

If the template (Elementor, etc.) injects its own padding vars, override with CSS variables + `!important` longhands so gutters actually match.

## Hard layout rules

1. Page root class (e.g. `svc-page`) owns gutter + pad tokens.
2. **No** page-wide max-width wrapper that shrinks content vs homepage.
3. Content is **left-aligned** with the homepage / global header content edge.
4. Hero and every section share the **same** horizontal gutter.
5. Full-bleed hero media only (edge-to-edge background plane + shade). No inset hero cards.

## Mandatory section order

1. **Hero** — full-bleed image, shade, breadcrumbs, eyebrow, H1, 1–2 short leads, primary + secondary CTA
2. **Overview** — copy left + dog-ear media right; accent span in title when branding a city/audience; textual inline links
3. **Need / when to call** — short head + card grid; accent icons; card hover = L→R accent **background** fill
4. **Process** — numbered steps + optional CTA line
5. **Service areas** — flip split (copy + city grid + textual areas link | dog-ear media)
6. **FAQ** — split: dog-ear photo | orange/accent accordion (`details`/`summary`); height animate open/close (~0.75s); hover/open = L→R fill on **summary only**
7. **Mid CTA** — band with phone / estimate CTAs
8. **Contact / estimate form** — form + dog-ear media; same gutter; no double padding
9. **Related services** — list of links; hover = L→R accent **background** fill

Skip a section only if the client has no content for it — never skip for “we’ll polish later.”

## Hover / interaction matrix

| Element | Hover behavior |
| --- | --- |
| Need cards | L→R background fill (`::before` `scaleX`); text/icons invert to readable on accent |
| FAQ summary | L→R background fill on summary row only |
| Overview inline textual links | L→R background fill |
| Related service links | L→R background fill |
| Service-areas textual link (e.g. “City Service Areas →”) | L→R **text color** fill only (black → accent). **No** background fill. Underline may follow text color. |

Implement L→R background fills with `::before { transform-origin: left; scaleX(0→1) }`, not instant color swaps.

Implement text-only fill with clipped gradient on the label (`background-clip: text` + `background-size` 0%→100%), and disable any button `::before` background on that control.

## Media rules

- Dog-ear clip on overview, FAQ photo, and form media.
- Prefer one strong real photo per block (service/context), not abstract gradients as the main idea.
- Keep form/FAQ media tall enough to balance the adjacent column (~560px class height where used).

## Build / delivery

- After CSS or markup changes: run the site build (e.g. `npm run build`).
- Do **not** push/deploy unless explicitly asked.
- Apply this standard to **all** sibling service pages in the same pass when asked to “do other services.”

## Agent checklist (run before calling a service page done)

- [ ] Root page class + shared gutter/pad tokens
- [ ] Hero full-bleed, left-aligned, same gutter as sections
- [ ] Section order matches list above
- [ ] Dog-ear on overview / FAQ / form media
- [ ] Accent on labels / key title spans / card icons
- [ ] Card, FAQ summary, related, overview-inline: L→R **bg** fill
- [ ] Areas textual link: L→R **text** fill only
- [ ] FAQ height animation works
- [ ] Form + related not double-padded
- [ ] Built locally; no unsolicited push

## How to use on a new website

1. Drop this file in the repo root (or `docs/`).
2. Add a Cursor rule that points at it and globs `**/service*.html` (or the site’s service page paths).
3. First message: “Follow `SERVICE_PAGE_STANDARD.md`. Build/adapt `[service]` from the template.”
4. Map class names once in CSS; do not invent a new interaction language per page.
