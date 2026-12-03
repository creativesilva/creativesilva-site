# SILVA GLASS FRAMEWORK

The locked design system for Chris Silva's **operational teacher tools**: the iOS "liquid glass, galaxy glow" look. **AI Studio** (`build-resources.html`, formerly Prompt Studio / Build Resources; renamed 2026-11-04) is the reference implementation, applied end to end across BOTH its tabs (Prompt Builder AND Resources) plus the Reference Library: one page-wide galaxy backdrop, one glass component set, one teal rollover. Roll this out slowly to the teacher portal, Equipment Manager, and other teacher tools.

**Scope.** This is for TEACHER TOOLS, plus one student-facing app Chris approved: the **student equipment store** (`reserve.html` + `css/store-glass.css`, glass since 2026-11-05). **Canvas student pages stay angular** (see `SILVA_ANGULAR_FRAMEWORK.md`); do not glass-ify them. The red/white portfolio and lightwriterz.org are untouched.

**Student store (shipped 2026-11-05, approved through mockup rounds 1 to 8).** `css/store-glass.css` layers the glass system over `store.css` (which keeps the structure and behavior hooks). Locked choices: the sign-in card is a required gate (no close button, the backdrop does not dismiss it, it reopens on Log out, "Not you?" steps back); no 3-step guide boxes; each fact shows once (the pickup room + teacher live only in the date panel note); pure-white line icons (`assets/Icons/store/*-tile-v2.png` up top, `*-dock-v2.png` on phones, min-line masks rebuilt from the `_src/` masters); on phones the four tiles become a dock anchored edge to edge at the bottom with rounded top corners, its container about 20% darker than the tiles, and ONE galaxy gradient flowing across all four tiles as a single compound shape (`background-size: calc(400% + 24px)`, per-tile `--gx`); the selected tile gets a brighter teal layer ON the gradient + a 2px teal ring + glow, and rollover lives only under `@media (hover:hover)` so it never sticks after a tap; phone product cards are sized by JS (`--card-fit-h`) so the first row ends 12px above the dock; product grids are always 4 equal columns on iPad and desktop (2 on phones) so every category keeps one card size. **Header (refined 2026-11-06):** the galaxy gradient title (`.pt-g`, the store name) spans the full width across the top with the control row lowered beneath it; on desktop the title falls inline-centered between the PV logo and the right icons, on a phone it sits on its own tight line above them (one compact bar, no wasted band). The hamburger menu is on the LEFT of the PV logo; the right cluster, in order, is the language globe, the profile (My Account), and the cart (a shopping-cart icon, renamed from Equipment Bag). Language is a circular glass **globe** button (the iOS keyboard globe): one tap flips EN/ES, and the SAME globe is used on the sign-in gate (the old EN/ES pill and the "Need help? Text us" line are retired).

**Store product card size lock (LOCKED 2026-12-03, Chris: "lock in a card size and make that size universal").** Every product card in a grid is the SAME height in every category at every width, by construction, never by luck: (1) the name block always reserves exactly TWO lines (`min-height: 2 x line-height`, `-webkit-line-clamp:2`), so a one-line name and a two-line name take the same space; (2) the stock line ALWAYS renders, and a card with nothing to show gets an invisible placeholder line (`.prod-stock-empty`, `visibility:hidden`) so a locked card is not shorter; (3) the kit tag (e.g. "3-Lens Kit") flows INLINE after the name when the card is wide enough to fit it on one line, and drops to its own line only when the card itself is narrow (a container query on `.prod`, `@container (max-width:220px)`), so the title is responsive to the CARD, not the screen; (4) the Add to Bag button is pinned to the bottom. Verify by MEASURING every card's height and button top in all four categories at 1440, 1180, 820, 390 and 360 widths: the spread must be 0px.

**Tile 7 surface (LOCKED 2026-12-02, rolled out everywhere 2026-12-03).** The store's glass pieces wear the "tile 7" finish from `css/store-glass-7.css`: a 2.5px beveled light ring (`--g7-ring`, a `::after` mask ring brightest top-left and bottom-right; 1.5px on small buttons), a light lift inside the lower half (`--g7-lift`), and a soft light glow thrown below the tile (`--g7-glow`, `--g7-glow-sm` for small buttons). It is on product cards, category tiles and the phone dock, the date tile, every pop-up sheet, the header buttons (menu, account, cart), the nav menu, toasts, and the language picker. Inner pieces inside a ringed tile (the date cards) get the lift only, never a ring inside a ring. Full-width bars (header, footer) get a lit bottom edge instead of a ring. A new store surface gets the same three tokens. Language is now picked on the sign-in card and changed in the profile (`.lang-seg`); the header globe is retired.

**Status: LOCKED 2026-11-04** (latest lock 2026-11-26: the §8 orientation law). Approved on AI Studio (v1.7); this is the canonical, locked system for continued Equipment Manager and teacher-tool development. Maintain it without being reminded. When a decision changes, update this file in the same session.

**Palette: Nebula Teal + Pink Spark (LOCKED 2026-11-05, AI Studio v1.9).** Chris reviewed a direction board and chose option A: a deep navy galaxy where teal leads the glow, indigo and violet clouds sit behind it, and three SOFT Pink Spark #E58FF5 clouds complete the nebula spectrum. The tokens in §1 and the recipe in §2 are this palette.

---

## 0. The feel, in one line

Deep navy galaxy space, lit from within: teal leads the glow, indigo and violet drift behind it, soft pink nebula clouds finish the spectrum. Soft frosted glass panels with a bright top edge, floating over a slow galaxy mesh. Rounded, calm, cohesive. Nothing square, nothing flat, nothing that reads "AI slop."

Three references it synthesizes: Apple iOS 26 Liquid Glass (material + rounded nav), Canva (draggable multi-detent sheets, tasteful gradients), the Alexa app (card-based, one obvious action).

---

## 1. Tokens (the single source of truth)

Copy this `:root` block into any teacher tool to adopt the system. Every value below is a LAW: use the token, never a one-off literal.

```css
:root{
  /* INK (page base: Abyss at the top, fading to Deep Navy) */
  --g-ink:#050816; --g-ink-2:#0a1d36;
  /* TEAL BRAND (the only UI hue) */
  --g-teal:#00b8b8; --g-teal-lt:#5ff0f0; --g-teal-deep:#007474;
  /* GALAXY ACCENTS: the Nebula Teal palette (backdrop mesh + glow ONLY, never a UI fill).
     Same values as the "Silva Galaxy Glass" chips in AI Studio > Resources > Color Palettes. */
  --g-nebula:#00b2b2; --g-teal-glow:#3ff0e0; --g-horizon:#2ee6d6; --g-indigo:#4e54d6; --g-violet:#7b5cff; --g-pink:#e58ff5;
  /* TEXT (cool white) */
  --g-text:#f3fbff; --g-muted:rgba(222,240,250,.82); --g-faint:rgba(205,226,240,.62);
  /* EDGES / LINES */
  --g-edge:rgba(150,235,245,.30); --g-edge-soft:rgba(150,225,245,.17);
  /* STATE */
  --g-warn:#f5b301; --g-ok:#3fa863; --g-danger:#ff7a7a;
  /* RADIUS (4 steps, nothing else) */
  --g-r-pill:999px;   /* pills, chips, circular buttons */
  --g-r-lg:20px;      /* cards, sheets, big panels */
  --g-r-md:14px;      /* rows, accordions, secondary panels */
  --g-r-sm:10px;      /* inputs, dropdowns, thumbnails, tool buttons */
  /* CONTROL HEIGHTS (2 steps, nothing else) */
  --g-ctrl-h:48px;    /* standard glass button / pill / input */
  --g-ctrl-h-sm:42px; /* compact row button / dense pill */
  /* GLASS MATERIAL (2 blurs, nothing in between) */
  --g-blur:blur(20px) saturate(150%);       /* panels, pills, controls */
  --g-blur-heavy:blur(28px) saturate(150%); /* the sheet, dock, overlays */
  /* FILLS */
  --g-glass:radial-gradient(125% 86% at 14% -10%, rgba(225,252,255,.20), transparent 54%), linear-gradient(160deg, rgba(0,184,184,.16), rgba(96,84,230,.10) 58%, rgba(8,16,40,.22));  /* panel */
  --g-glass-quiet:radial-gradient(125% 86% at 14% -10%, rgba(225,252,255,.13), transparent 54%), linear-gradient(160deg, rgba(0,184,184,.11), rgba(96,84,230,.07) 58%, rgba(8,16,40,.16)); /* input / calm surface */
  --g-primary:linear-gradient(135deg, var(--g-teal-lt), var(--g-teal));  /* the one bright action */
  /* SPECULAR + SHADOW (depth) */
  --g-spec:inset 0 1px 0 rgba(230,252,255,.36);
  --g-spec-strong:inset 0 2px 0 rgba(230,252,255,.62), inset 1px 0 0 rgba(190,245,255,.22), inset -1px 0 0 rgba(0,0,0,.24), inset 0 -1px 0 rgba(0,0,0,.36);
  --g-shadow-sm:0 6px 16px rgba(0,0,0,.24);
  --g-shadow:0 12px 30px rgba(0,0,0,.34);
  --g-shadow-lg:0 18px 54px rgba(0,0,0,.5);
  --g-glow:0 0 18px 2px rgba(95,240,240,.4), 0 0 30px 6px rgba(132,80,226,.22);  /* ready / active pulse */
  /* SPACING (6 steps) */
  --g-s1:4px; --g-s2:8px; --g-s3:12px; --g-s4:16px; --g-s5:22px; --g-s6:32px;
  /* TYPE */
  --g-font:'Oswald',system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif; /* heads, labels, buttons */
  --g-body:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif; /* paragraphs, inputs */
}
```

> AI Studio's existing `--pbg-*` / `--pvb-*` tokens are this same system under older names; new work and the rollout use the `--g-*` names above.

---

## 2. Material laws (what makes a surface "glass")

Every panel, pill, card, control, and chip is built from the same four layers. Never skip the edge or the specular, that is what sells the glass.

1. **Fill:** `background: var(--g-glass)` (or `--g-glass-quiet` for calm/input surfaces, `--g-primary` for the one bright action).
2. **Blur:** `backdrop-filter: var(--g-blur)` (+ `-webkit-` twin). Heavy blur ONLY for the sheet/dock/overlays.
3. **Edge:** `border: 1px solid var(--g-edge)` (`--g-edge-soft` for quiet surfaces).
4. **Specular + shadow:** `box-shadow: var(--g-shadow-sm), var(--g-spec);` The inset top highlight is mandatory; depth shadow scales with elevation (`-sm` controls, base panels, `-lg` the sheet).

**Hierarchy, not uniformity.** Vary elevation so the eye reads depth: backdrop (mesh) < panel < card < pill < the one bright primary. Don't make every surface the same brightness.

**Galaxy backdrop (Nebula Teal, LOCKED 2026-11-05).** One fixed layer behind EVERY tab (`.pbg-bg` in AI Studio): a vertical base gradient `#050816 0%, #07122a 36%, #0a1d36 68%, #0b2a3c 100%`, a `.pbg-mesh` of 12 soft radial clouds (`filter:blur(40px) saturate(150%) brightness(1.1)`, `mix-blend-mode:screen`, inset -25%, slow 34s drift) and a `.pbg-glow` of soft halos plus star points (6s breathe).
- **Cloud stack, top layer first:** the teal main glow (top-left, the brightest), a soft Pink Spark wisp (top-right), indigo, violet, the Pink Spark cloud (right), deep teal (center), a soft Pink Spark haze (lower-left), teal light (left), teal (lower-right), indigo (lower-left), then the horizon teal glow along the bottom.
- **Teal always leads.** Pink sits ABOVE indigo/violet but BELOW the main teal. Keep pink SOFT (option A: three clouds at .42 to .62 alpha); it never out-shines the teal, never becomes a UI fill.
- **Placement math.** The mesh is inset -25%, so a cloud meant for visible position v% goes at mesh 16.7 + 0.666v. Off-screen clouds are wasted paint.
- **Copy, don't re-derive.** Take `.pbg-bg`, `.pbg-mesh` and `.pbg-glow` from `build-resources.html` verbatim. Accents live ONLY here (plus the one sheet rim), never in a button or panel fill. Paint it only while the tool is on screen.

**Fallbacks (required).** `@media (prefers-reduced-transparency:reduce)` drop blur, use a solid `--g-ink` tint. `@media (prefers-reduced-motion:reduce)` freeze the drift/glow. Reduced transparency must stay legible.

**Blur does not nest (LOCKED 2026-11-08).** A `backdrop-filter` inside an element that already has one does nothing: the inner blur samples the already-blurred parent, so the frost reads flat and dead. Any frosted overlay (a menu, popover, sheet, or toast) that lives inside a blurred ancestor (a glass header, a glass card) must be **portaled to `<body>` on open** and positioned with `position:fixed`, or its frost silently fails. This is why the Equipment Manager hamburger menu moves to `<body>` when it opens. Same trap as the `backdrop-filter` dropdown issue noted in memory; the fix is always: lift the overlay out of the blurred ancestor.

---

## 3. Radius law

Four radii, nothing else. **Zero `border-radius:0` anywhere.**

| Token | Use |
|---|---|
| `--g-r-pill` 999px | pills, chips, segmented buttons, circular icon buttons, badges |
| `--g-r-lg` 20px | the card, the sheet, top-level panels |
| `--g-r-md` 14px | list rows, accordions, nested panels, the build-order rows |
| `--g-r-sm` 10px | text inputs, dropdowns, thumbnails, small tool buttons, menu items |

---

## 4. Color law

- **Teal is the only UI hue.** `--g-teal` / `--g-teal-lt` / `--g-teal-deep` for actions, accents, active states, edges.
- **Galaxy accents** (nebula teal, horizon, indigo, violet, Pink Spark) appear ONLY in the backdrop mesh/glow and the one sheet rim. Never a button, panel, or text color.
- **Text:** `--g-text` for primary, `--g-muted` for secondary, `--g-faint` for tertiary. Bright text on dark glass; keep contrast legible.
- **State:** amber `--g-warn` for cautions, green `--g-ok` for success, soft red `--g-danger` for errors. These are the ONLY non-teal UI colors, and only for state.
- On a bright `--g-primary` fill, text/icons are ink `#04110f`, not white.

---

## 5. Type + tracking

Oswald for anything structural (heads, labels, buttons, eyebrows, chips). System body font for paragraphs and input text.

| Role | Size | Weight | Tracking | Case |
|---|---|---|---|---|
| hero (page/card title) | 1.32rem | 800 | .01em | none |
| title (section/panel) | 1.02rem | 700 | .02em | none |
| label (control, eyebrow-strong) | .84rem | 700 | .08em | UPPER |
| body | .8rem | 400 to 600 | .02em | none |
| micro (meta, chip) | .72rem | 700 | .06em | UPPER |
| eyebrow (kicker) | .6rem | 700 | .2em | UPPER |

Tracking tokens, pick one: tight `.02em`, normal `.04em`, wide `.08em`, eyebrow `.2em`. No in-between values.

---

## 6. Components

Build everything from these. One spec each, no one-offs.

- **Control heights (LOCKED 2026-11-04; dense-strip tier added 2026-12-01).** Every glass button / pill / input is ONE of these locked heights: `--g-ctrl-h` (48px) standard, `--g-ctrl-h-sm` (42px) compact rows, and `--att-ctrl-h` (38px) for a DENSE control strip, a single row packing many pills (e.g. the Attendance Manager header: period tabs + present/A/T/L tally + See Log + lock slider + full-screen). No one-off heights anywhere, so controls line up and read as one system. The 38px tier is a shared `:root` token, so it also drives the reservation-card padlock, which must match the attendance lock exactly. When a dense strip is involved, drive EVERY pill in it from that one token; never hand-size a single pill. Approved by Chris 2026-12-01 (he flagged mismatched "random pillshape sizes" in the attendance header). See the `attendance-manager` memory.
- **Rollover (LOCKED 2026-11-04, the universal glass action).** A glass control at rest is `--g-glass`; on hover/active its face fills `--g-primary` with ink (`#04110f`) text, `transition .16s to .18s ease`. Teal is never a permanent per-control state (that reads harsh); it is the rollover. `:active` adds `filter:brightness(.94)`.
- **Primary button / pill.** `--g-primary` fill, ink text, `--g-r-pill`, `--g-ctrl-h`, `var(--g-shadow-sm), var(--g-spec)`. Hover `filter:brightness(1.07)`. The ONE bright-at-rest thing in a view (a submit/confirm), used sparingly.
- **Secondary / glass button.** `--g-glass`, `--g-text`, `--g-blur`, `--g-edge`, `--g-r-pill`, `--g-ctrl-h`, `var(--g-spec)`. Uses the universal rollover above.
- **Icon button.** Circular (`--g-r-pill`, equal w/h, 44px min on touch) OR a pill half, `--g-ctrl-h`/`-sm`. Glass at rest; the teal fill arrives on the rollover, not as a permanent state. Icon only where the meaning is obvious to the owner.
- **Split pill (LOCKED 2026-11-04).** ONE glass capsule (`--g-glass`, `--g-blur`, `--g-edge`, `--g-r-pill`, `--g-ctrl-h`/`-sm`) split by a hairline `--g-edge-soft` divider into two equal icon halves: download left, copy right. BOTH halves are glass at rest, no permanently-bright half and no harsh dark→bright break; the teal fills only the HOVERED half (the universal rollover). Success flashes `--g-primary` + a 2px inset ring (`.ok`). The SAME pill is used in the composed-prompt footer and in every build-order row, identical.
- **Segmented control / tabs.** A pill track; the active segment is a brighter inset glass pill (`--g-glass-quiet`, `--g-r-md`, teal text + `--g-spec`), NEVER a square box with an underline. Hover is a faint teal wash. The count badge is a small teal `--g-r-pill` chip.
- **Page header / top bar.** The whole top chrome is glass too (it is the first thing seen; a flat or angular header breaks the theme). The sticky bar is translucent + heavy blur so the galaxy shows through (no bright accent border). The title sits in a rounded frosted glass panel (`--g-r-lg`, `--g-glass-quiet`), NO heavy left-bar accent. Nav destinations are glass buttons (`--g-r-md`, universal teal rollover); the one primary door may be a touch teal-tinted. Scope header overrides to the tool's own page so a shared site header elsewhere (e.g. the angular catalog) is untouched. Keep only the doors the owner uses: AI Studio carries exactly two icon buttons (Catalog, and the real ChatGPT mark drawn in `currentColor` so it takes the glass style). The title is white to teal-light gradient text (`linear-gradient(92deg,#fff 0%,#c9fbf4 42%,#3ff0e0 100%)`, background-clipped) carried by an inner `<span class="pt-g">`, never by the h1 itself: gradient or flex sizing on the h1 breaks the header row. Brand marks are clean vector paths checked against a reference image of the real mark; never hand-shortened coordinates (the v1.8.3 lesson: a hand-rounded ChatGPT path drew broken). **Language toggle (LOCKED 2026-11-06, the student store).** A bilingual tool flips languages with a circular glass **globe** button (the iOS keyboard globe icon, `.lang-globe`), glass at rest with the teal rollover, never an "EN | ES" text pill. The SAME globe is used everywhere the language can change in that tool (header AND the sign-in gate), so the control reads as one thing. **Title-spanning header (the store option).** The `.pt-g` gradient title may instead span the full header width with the icon row lowered beneath it: inline-centered between the left mark and the right icons on desktop, its own tight line above the icons on a phone. One compact bar, the min-height hugs the content (no empty band).
- **Card / panel.** `--g-glass`, `--g-r-lg`, `--g-blur`, `--g-edge`, `var(--g-shadow), var(--g-spec-strong)`. Header row stays put; only the body scrolls.
- **Sheet rim.** The controls sheet carries ONE 1.5px light along its top edge (`.pbg-sheet::after`, inset 18px each side: transparent, teal light `#3FF0E0`, periwinkle, Pink Spark, transparent) and a faint teal halo in its shadow (`0 -6px 34px rgba(46,230,214,.20)`). No other component gets a rim.
- **Row (list item).** `--g-r-md`, `--g-glass` (quiet), `--g-blur`, left controls centered to the row, variable-width content in a reserved width so columns never zig-zag (the no-wave law).
- **Input / dropdown.** `--g-r-sm`, `--g-glass-quiet`, a light `--g-blur`, `--g-edge-soft`; focus lifts the edge to `--g-edge`/teal. NEVER square, never a flat black box. Dropdown menus are glass panels with `--g-r-md`; options are `--g-r-sm` rows with a teal active state.
- **Frosted dropdown / autocomplete list (LOCKED 2026-12-02, Chris: "a soft gaussian blur ... the Apple iOS look ... making the text readable").** A list that drops under a field must (1) **portal to `<body>` on open** and sit `position:fixed` under the field, pinned to the field's own left edge and width (re-placed on scroll and resize), because a dropdown inside a blurred toolbar cannot blur (Blur does not nest); (2) use the **heavy frost** `--g-blur-heavy` (blur 28px, saturate 150%) so whatever is behind becomes soft color, never readable shapes; (3) lay `--g-glass` over a **tinted readable base** (`linear-gradient(180deg, rgba(10,24,42,.62), rgba(14,18,48,.70))`) so white names stay legible over any card, including bright gold queue text; (4) sit above the nav (`z-index:140`); (5) hide any helper or status line under the field while the list is open so the two never stack; (6) keep outside-click closing it, excluding both the field and the portaled list. Reference: the Equipment Manager student search (`.stubar-ac.is-portaled`, `stuBarPlace()`).
- **Notification banners, macOS style (LOCKED 2026-12-02, Chris: "swipe away or close them quickly ... look more like macOS and pinned to the right").** Banners stack in the **top-right corner** (fixed, 14px in, about 360px wide), **newest on top**, and **slide in from the right**. Each is a frosted dark card (radius 18px, `blur(28px) saturate(170%)` over `rgba(38,40,56,.60)`) with a rounded-square colored icon, a bold title, a gray "now" time on the right, and a one-line gray subtitle. Close three ways: the **round X** at the top-left corner (shows on hover, always shown on touch screens), a **swipe or drag to the right** (past about 90px, or a quick flick), or **Clear All**. Tapping a banner without dragging opens it. Hover pauses the auto-hide (9 seconds). At most **4 show at once**; a "N more" pill opens the bell panel, and a **Clear All** pill appears whenever 2 or more are up. Reference: Equipment Manager `notifBanner()`, `nbLayout()`.
- **Accordion.** Glass row header (`--g-r-md`, min-height `--g-ctrl-h`), chevron rotates (45deg to -135deg), body reveals. Ships COLLAPSED; single-open where a group picker. Selected item can ride the collapsed header. Nested sub-accordions share the same glass, one step quieter. ALL accordions in one tool read identical: no heavy per-item left-bar accents, just the clean all-around glass edge.
- **Browse / media card (library + gallery).** A glass frame (`--g-r-md`, `--g-glass-quiet`, `--g-edge-soft`, flex column, uniform height in a `repeat(auto-fill, minmax(~190px, 1fr))` grid). Top = an image tile that fills LARGE (give photos an `aspect-ratio`, not a short fixed height). The image is `object-fit:contain` (never clipped); the empty space is filled by a **frosted blur of the image itself** (`::before`, the image as `cover`, `blur(22px) brightness(.66) scale(1.3)`), NEVER a white or black bar. Logos / line-art are the one exception: keep a LIGHT ground (`#f4f6f6` or a per-item inline bg) so a transparent brand mark stays visible. Then name + an uppercase micro-format label, then the action pill (below). Opens a glass lightbox (rounded frame, circular glass close + nav).
- **Card action pill.** The per-card actions (copy image / copy URL / download) are ONE connected glass icon pill (`--g-r-pill`, `--g-glass`, `--g-blur`, `--g-edge`), split into equal **icon** segments by hairline `--g-edge-soft` dividers; teal `--g-primary` fills only the hovered segment (the split-pill language). Icons, not word chips, and never mixed per-action accent colors. Copy feedback is CLASS-BASED (a teal flash + ring), never a textContent swap, so the icon is never overwritten. In a uniform grid the pill keeps ONE fixed footprint; a card with fewer actions (an `.ai` master has no copy-as-image) splits the same width. Reference-card tools in the builder are the same single connected pill (view / copy / link / download), never separate buttons.
- **Variant card (Nike-style colorway logic, LOCKED 2026-11-04).** When one asset ships in several colors, formats or versions, show ONE card with a selector, never a tile per file (redundant tiles are a self-audit FAIL; catch them without being told). Glossy circular color dots (inset highlight + soft drop; the fill IS the color); the selected dot gets an Apple-style ring with a gap (`outline` + `outline-offset:2px`), never a heavy halo. Mouse hover previews a color, moving off returns to the selection, click selects (touch = tap to select). A PNG | SVG mini segmented toggle appears ONLY when every color ships both formats; text versions (JPG | RAW, Template | Full Set) are segments that share the action pill's exact footprint. A live sub-line names the selection (`COLOR · FORMAT`). Image, download, copy, copy URL and the lightbox all follow the selection; the lightbox ground matches the tile so a white glyph never lands on white. Icon tiles: a deep radial glow ground for bright glyphs, a light ground (`.tone-light`, image `mix-blend-mode:multiply` so a white matte melts away) for dark line icons. Long families sit in collapsed sub-accordions with counts. Reference: AI Studio > Resources > Icons (`.ic-grid`).
- **Palette chip.** A compact `--g-ctrl-h` glass chip: glossy swatch circle (with a soft glow of its own color) | name + uppercase role | monospace hex chip. The whole chip copies the hex (teal flash). Auto-fill grid, one row on wide screens, one column on a phone. Never a giant color block.
- **Ingredient / export row.** A two-line glass grid: a 64px blur-filled thumbnail spanning both lines | line 1 = step number pill + label (one line, ellipsis) | line 2 = remove (left) + the action pill (right). Nothing overlaps at phone width.
- **Chip / badge.** `--g-r-pill`, teal fill or teal-tinted glass, micro type.
- **Warning strip.** Non-blocking. Amber `--g-warn` (caution) or teal (tip) tinted glass row, `--g-r-md`, a round `!` icon. Lives where the user acts (e.g., top of the build order). Never blocks.
- **Modal / pop-out.** Floats above everything incl. the nav (z-index above the sticky nav). Capped to the viewport as a flex column: header pinned, only the body scrolls. One unified window per item with its full action set. (See the locked pop-out rules in `CLAUDE.md`.)
- **Menu / popover (opened by a button) (LOCKED 2026-11-08).** A menu takes on the **glass of the button that opens it**: the same fill family and tint, translucent and frosted, never a flat near-opaque dark box. The Equipment Manager hamburger menu wears the hamburger button's teal `--g-glass` (a soft teal-to-indigo glass, about 10% lighter than the old dark box). It **portals to `<body>` on open** (see the "Blur does not nest" law in §2) and is positioned `fixed` just under its trigger, so its `backdrop-filter` actually blurs the board behind it; the outside-click handler must exclude BOTH the trigger and the portaled menu so a click inside the menu does not close it. **Framework rule: any menu inherits the properties of the control that deploys it, and lifts out of any blurred ancestor so its own frost works.**

---

## 7. Layout + spacing

- Spacing comes from the 6-step scale (`--g-s1`..`--g-s6`). Gutters on phone are `--g-s4` (16px) minimum, with safe-area insets.
- **Alignment / no-wave (LOCKED).** In any repeated row, items line up in straight vertical columns across rows. Vertically center a row's items; give variable-width content (a name, a date, a count) a reserved fixed width + tabular digits so nothing beside it shifts. Verify by measuring `getBoundingClientRect().left` (0px spread), not by eye.
- **Row lock (LOCKED 2026-11-04, non-negotiable).** A row can never stagger, at any width, in any state. Build it into the structure so it cannot happen, never fix it by nudging:
  - **Field grids (label over control):** each field is a CSS subgrid of the grid's rows (label / control / optional extra), so every field in a row shares ONE label track and ONE control track; labels bottom-align onto their control. Column count comes from the container's own width (container queries), so every column is about 260px or more and labels stay on ONE line. Phones get ONE column (labels never wrap beside a neighbor).
  - **Card grids:** media / name block that reserves its lines (two name lines, clamped) / selectors / action pill pinned to the bottom (`margin-top:auto`), cards stretched to one height. A pill or dot row never sits directly under text that can wrap.
  - **Action rows:** a CSS grid of equal columns (label on its own line above), never a wrapping flex row that orphans one button.
  - **Stacked controls:** controls stacked in one column share both edges (full width).
  - **The gate:** run `tools/align-audit.js` (`silvaAlignAudit()`) on every tab, pane and opened accordion at 390, 1024, 1366, 1440 and 2560 widths. It flags staggered rows, control or pill drift, mismatched label line counts, ragged card heights and wrapping rows that do not form straight columns. Ship only at 0 flags.
- **One navigation at a time, never none.** On a phone exactly ONE nav shows at rest: the in-sheet tab strip at the half detent (the dock is hidden there, Chris's design) and the bottom dock at full height; they crossfade as the sheet moves. Never both at rest, never neither. The strip is equal columns that always fit the phone width (no sideways scroll, no clipped label). iPad and desktop use the in-pane tabs.
- **Scroll edge effect.** Scrolling content dissolves at a pane's edges (a soft mask), never a hard slice under a bar; the top fade appears only once the pane is scrolled.
- **Best use of space.** Design wide-first for a 27" 4K monitor and iPad Pro landscape: a responsive multi-column glass workspace, then reflow to one stacked column at phone width. A single sparse full-width column on a big screen is a FAIL.
- **Glanceable.** Compact by default, detail on interaction (expand, pop-out). Not a wall of text.
- **One edge line.** The header and the content share ONE max-width (1500px, 1760px at 4K) and the same 26px gutters, so their left and right edges sit on one line (measure: 0px drift).
- **Balanced panes (LOCKED 2026-11-04).** In the 2-column workspace both panes stretch to ONE shared height (`align-items:stretch`), capped to the viewport; each scrolls inside. Never a short pane beside a tall one with empty galaxy under it.

---

## 8. Responsive law: three tiers, mobile vertical-first

Optimize explicitly for all three. Detect the tier by capability, not width alone.

- **Mobile iPhone (vertical priority).** `@media (max-width:820px), (pointer:coarse) and (max-width:940px)`. A phone (portrait OR landscape) ALWAYS gets the vertical, single-column, thumb-reachable layout: the draggable multi-detent glass **sheet** + a bottom **dock** for navigation, content stacked top to bottom. The sheet swipes CLEAR to the top: the panel is fixed full-screen (with a scroll guard so a focused field can never scroll it), and as the sheet rises past the header it pushes the header up and away; swiping down brings the header back. Never the 2-column workspace on a phone. 44px minimum tap targets, 16px gutters, safe-area insets. The JS `isPhone()` mirrors this media query (touch + narrow), so behavior and layout agree.
- **iPad Pro / tablet.** `@media (pointer:coarse) and (min-width:821px)`. The 2-column glass workspace (controls + sticky card), tuned for touch: 44px+ tap targets, no hover-only affordances, generous spacing. Handle iPad Pro portrait (1024) and landscape (1366) both; the controls column is `clamp(360px, 33vw, 460px)`.
- **Desktop.** `@media (pointer:fine) and (min-width:821px)`. The 2-column glass workspace with hover states and mouse-scale targets. `@media (min-width:1500px)` widens the controls column. **27" 4K tier** `@media (min-width:1900px)`: max-width 1760px, the card column `clamp(440px, 26vw, 540px)`, 2-up grids become 3-up, icon/media grids auto-fill to ~9 across.
- **Orientation (LOCKED 2026-11-26).** Never force an orientation or show a "rotate your device" gate. A teacher tool renders full in BOTH portrait and landscape at its tier; the attendance roll-taker reads the whole seating chart either way. (A rotate-to-portrait gate was tried on the roll-taker and pulled: the console's primary surface is the iPad in landscape.)

Rule of thumb: **phone = sheet + dock, one column; iPad + desktop = two-column workspace.** When in doubt on a phone, stack vertically.

---

## 9. Motion

- Sheet detents: `transform: translateY` with `cubic-bezier(.32,.72,0,1)`, ~.44s; velocity snap; position-linked dock fade.
- Micro-interactions ~.15s (`filter`, `background`, `box-shadow`). Copy/success: a brief teal `--g-glow` pulse, never a layout shift.
- Backdrop mesh drifts slowly (~34s) and the glow breathes (~6s). Everything respects `prefers-reduced-motion`.

---

## 10. Do / Don't

**Do:** use the tokens; keep teal the only UI hue; give every surface an edge + specular; vary elevation; collapse accordions by default; lead with the content, one bright action per view; measure alignment; test wide AND narrow AND a phone; keep copy plain and short.

**Don't:** `border-radius:0` or square controls; flat black input boxes; glass panels on a flat-black tab (the galaxy goes behind EVERY tab); a galaxy accent as a UI fill; mixed per-action accent colors on a card's buttons (one unified glass chip); ANY left-bar accent (a teal/gold vertical stripe-chip beside a label, or a thick colored left border on a card / row / accordion / the prompt box): the framework has no left-bars, use a clean all-around glass edge; a second bright action competing with the primary; one-off blur/gradient/radius/type values; a sparse single column on a big screen; **how-to / instructional copy on a single-user teacher tool (label it, never explain how to use it, the owner knows); emojis in student-facing copy; em dashes anywhere.**

---

## 11. Rollout checklist (per teacher tool)

1. Drop in the §1 `:root` tokens and the galaxy backdrop (`.pbg-bg` + mesh + glow) as ONE page-wide fixed layer behind EVERY tab/panel, at `z-index:-1` under all content (a child of `<body>`, never trapped inside one panel). The whole tool (every tab, every scroll region) shares the one galaxy glow; glass panels float on it, never on flat black.
2. Replace every surface with a §6 component; delete square/flat styles and every `radius:0`.
3. Collapse radii to the 4 tokens, blur to the 2 tokens, gradients to glass + primary, type to the §5 ramp.
4. Wire the §8 three tiers; confirm phone = sheet/dock vertical, iPad/desktop = 2-col.
5. Audit: glanceable, best-use-of-space, uniform, aligned (measure, 0px wave), cohesive. Run `tools/align-audit.js` on every tab, pane and opened accordion at all five widths and ship only at 0 flags. Fix before shipping.
6. Verify live on desktop, iPad Pro width, and a phone. Then push and confirm live.

Canvas student pages are out of scope. Teacher tools only, plus the student equipment store (Chris approved 2026-11-05).
