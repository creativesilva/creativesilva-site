# LIQUID GLASS - Universal UI Framework

A portable, reskinnable "liquid glass" design system: iOS-style frosted glass panels floating over a soft, lit atmosphere. It was proven end to end in a shipped product (an operations console plus a storefront) and is generalized here so **any** new build can adopt it, then reskin it to its own brand by swapping one small block of color tokens.

**This is a handoff.** Hand it to a new repo or a new developer as-is. It assumes no prior product, no brand, and no framework. Drop in a skin, drop in the structure, build from the component specs, run the gates. Done.

---

## How this doc is organized: two layers

- **SKIN** (section 1) is the colors, the atmosphere, and the fonts. It is the **only** part you change per build. Swap the skin, keep everything else, and the product still reads as one cohesive system.
- **STRUCTURE** (sections 2 onward) is the materials, radii, control heights, blur, spacing, type ramp, components, layout laws, motion, and accessibility. These are fixed. Do **not** fork them per screen or per build. The rigidity is the point: it is what keeps every surface and every build in the family consistent.

**The promise:** to rebrand, edit the SKIN block and nothing else.

Two complete skins ship below. **Nebula Teal** (dark, the original) and **Rose Pearl** (light: magenta, pearl white, silver). Author a third the same way by filling every token.

**The feel, in one line.** Soft frosted glass with a bright edge, floating over a slow, lit atmosphere. Rounded, calm, cohesive. Nothing square, nothing flat, nothing that reads as generic.

Three references it synthesizes: Apple iOS Liquid Glass (material and rounded nav), Canva (draggable multi-detent sheets, tasteful gradients), the Alexa app (card-based, one obvious action per view).

---

## 1. The SKIN layer (the only thing you swap)

A skin is a single `:root` block of color, atmosphere, and font tokens. Every structure token (radius, height, blur, spacing, the type ramp) lives in section 2 and never moves.

A skin answers four questions:

1. **Ground.** Is the app dark (deep space) or light (pearl)? Two base-gradient stops.
2. **Accent.** The ONE brand hue that leads every action and active state. Three shades: base, light, deep.
3. **Atmosphere.** The soft background clouds that light the ground (4 to 6 hues). Backdrop only, never a UI fill.
4. **Neutrals + material.** Text, edges, glass fills, specular, shadow, and state colors, all keyed to the ground. Plus the two font families.

### Skin A - "Nebula Teal" (dark, original)

```css
:root{
  /* GROUND (dark: abyss to deep navy) */
  --g-ground-1:#050816; --g-ground-2:#0a1d36;
  /* ACCENT (the one UI hue) */
  --g-accent:#00b8b8; --g-accent-lt:#5ff0f0; --g-accent-deep:#007474;
  /* ATMOSPHERE (backdrop mesh + glow ONLY) */
  --g-atm-lead:#00b2b2; --g-atm-2:#3ff0e0; --g-atm-3:#4e54d6; --g-atm-4:#7b5cff; --g-atm-spark:#e58ff5;
  /* TEXT (cool white on dark) */
  --g-text:#f3fbff; --g-muted:rgba(222,240,250,.82); --g-faint:rgba(205,226,240,.62);
  /* EDGES (bright cool hairlines) */
  --g-edge:rgba(150,235,245,.30); --g-edge-soft:rgba(150,225,245,.17);
  /* GLASS FILLS (accent-tinted over a dark ground) */
  --g-glass:radial-gradient(125% 86% at 14% -10%, rgba(225,252,255,.20), transparent 54%), linear-gradient(160deg, rgba(0,184,184,.16), rgba(96,84,230,.10) 58%, rgba(8,16,40,.22));
  --g-glass-quiet:radial-gradient(125% 86% at 14% -10%, rgba(225,252,255,.13), transparent 54%), linear-gradient(160deg, rgba(0,184,184,.11), rgba(96,84,230,.07) 58%, rgba(8,16,40,.16));
  --g-primary:linear-gradient(135deg, var(--g-accent-lt), var(--g-accent));
  --g-on-primary:#04110f;   /* ink that rides on a bright accent fill */
  /* SPECULAR + SHADOW (dark ground: bright top edge, deep shadow) */
  --g-spec:inset 0 1px 0 rgba(230,252,255,.36);
  --g-shadow-sm:0 6px 16px rgba(0,0,0,.24); --g-shadow:0 12px 30px rgba(0,0,0,.34); --g-shadow-lg:0 18px 54px rgba(0,0,0,.5);
  --g-glow:0 0 18px 2px rgba(95,240,240,.40), 0 0 30px 6px rgba(132,80,226,.22);
  /* STATE (the only non-accent UI colors) */
  --g-warn:#f5b301; --g-ok:#3fa863; --g-danger:#ff7a7a;
  /* FONTS (family is a skin choice; the ramp in section 6 is fixed) */
  --g-font:'Oswald',system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;   /* heads, labels, buttons */
  --g-body:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;  /* paragraphs, inputs */
}
```

### Skin B - "Rose Pearl" (light; magenta / pearl / silver health starting point)

A luminous light skin: pearl-white surfaces, a magenta and orchid accent that leads, silver hairlines, and a soft rose-lilac aurora in place of the deep galaxy. Calm, clean, trustworthy, the register wellness and health apps want. These are **starting values**, tune to taste.

```css
:root{
  /* GROUND (light: warm pearl to cool silver mist) */
  --g-ground-1:#f8f5f9; --g-ground-2:#eceaf1;
  /* ACCENT (magenta / orchid leads) */
  --g-accent:#d6459c; --g-accent-lt:#f58fd0; --g-accent-deep:#9b2f73;
  /* ATMOSPHERE (soft pastel aurora: rose, orchid, lilac, periwinkle, champagne) */
  --g-atm-lead:#e879c0; --g-atm-2:#f3a9d6; --g-atm-3:#b48cf0; --g-atm-4:#9fb0e8; --g-atm-spark:#ffe3c2;
  /* TEXT (deep plum ink on pearl) */
  --g-text:#2a2130; --g-muted:rgba(52,40,60,.72); --g-faint:rgba(70,58,80,.52);
  /* EDGES (silver / platinum hairlines) */
  --g-edge:rgba(120,110,135,.34); --g-edge-soft:rgba(140,132,155,.20);
  /* GLASS FILLS (pearl-white translucency, faint rose tint, over a light ground) */
  --g-glass:radial-gradient(125% 86% at 14% -10%, rgba(255,255,255,.72), transparent 56%), linear-gradient(160deg, rgba(255,255,255,.55), rgba(244,228,244,.42) 60%, rgba(228,222,236,.40));
  --g-glass-quiet:radial-gradient(125% 86% at 14% -10%, rgba(255,255,255,.55), transparent 56%), linear-gradient(160deg, rgba(255,255,255,.42), rgba(246,236,246,.30) 60%, rgba(232,227,239,.30));
  --g-primary:linear-gradient(135deg, var(--g-accent-lt), var(--g-accent));
  --g-on-primary:#ffffff;   /* white rides on a saturated magenta fill */
  /* SPECULAR + SHADOW (light ground: soft inner glow, soft cool shadow, no hard bright edge) */
  --g-spec:inset 0 1px 0 rgba(255,255,255,.75);
  --g-shadow-sm:0 6px 16px rgba(80,60,95,.12); --g-shadow:0 14px 32px rgba(80,60,95,.16); --g-shadow-lg:0 22px 56px rgba(80,60,95,.22);
  --g-glow:0 0 18px 2px rgba(214,69,156,.28), 0 0 30px 6px rgba(180,140,240,.18);
  /* STATE */
  --g-warn:#c98a00; --g-ok:#2f9e6a; --g-danger:#e0556e;
  /* FONTS (humanist and calm for health; the ramp stays fixed) */
  --g-font:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;
  --g-body:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;
}
```

### Reskin rules (so a new skin still reads as this system)

- **One accent, always.** The accent is the only UI hue. Everything interactive is glass at rest and fills with the accent on rollover. More than one lead hue breaks the system.
- **Atmosphere stays in the backdrop** (and the one sheet rim). Never let an atmosphere color become a button, panel, or text fill.
- **Match the material to the ground.** On dark: cool-white text, bright hairline edges, a bright inset top highlight, deep shadows. On light: dark ink text, silver hairlines, a soft white inner glow, soft cool shadows. A hard bright edge on a light ground looks like plastic, not glass.
- **Keep the atmosphere soft.** Low-opacity clouds, especially on a light ground, so text stays legible over them.
- **State colors stay distinct from the accent** and tuned for the ground's contrast.
- **Fonts are a skin choice; the ramp is not.** Swap the two families; never change the sizes, weights, or tracking in section 6.

---

## 2. STRUCTURE tokens (fixed, shared by every skin)

Paste this block alongside a skin. These values never change per build. They are what make two different-looking builds still feel like one family.

```css
:root{
  /* RADIUS (4 steps, nothing else) */
  --g-r-pill:999px;   /* pills, chips, circular buttons */
  --g-r-lg:20px;      /* cards, sheets, big panels */
  --g-r-md:14px;      /* rows, accordions, secondary panels */
  --g-r-sm:10px;      /* inputs, dropdowns, thumbnails, tool buttons */
  /* CONTROL HEIGHTS (2 steps, nothing else) */
  --g-ctrl-h:48px;    /* standard glass button / pill / input */
  --g-ctrl-h-sm:42px; /* compact row button / dense pill */
  /* BLUR (2 steps, nothing in between) */
  --g-blur:blur(20px) saturate(150%);        /* panels, pills, controls */
  --g-blur-heavy:blur(28px) saturate(150%);  /* the sheet, dock, overlays */
  /* SPACING (6 steps) */
  --g-s1:4px; --g-s2:8px; --g-s3:12px; --g-s4:16px; --g-s5:22px; --g-s6:32px;
  /* SPECULAR, STRONG (depth edge for big panels) */
  --g-spec-strong:inset 0 2px 0 rgba(255,255,255,.52), inset 1px 0 0 rgba(255,255,255,.18), inset -1px 0 0 rgba(0,0,0,.10), inset 0 -1px 0 rgba(0,0,0,.14);
}
```

> On a dark ground, bump the `--g-spec-strong` dark insets toward `rgba(0,0,0,.24)` and `.36`; on a light ground keep them soft as above. That single value is the only structure token with a per-ground nudge.

---

## 3. Material laws (what makes a surface "glass")

Every panel, pill, card, control, and chip is built from the same four layers. Never skip the edge or the specular: that is what sells the glass.

1. **Fill:** `background: var(--g-glass)` (or `--g-glass-quiet` for calm and input surfaces, `--g-primary` for the one bright action).
2. **Blur:** `backdrop-filter: var(--g-blur)` (and the `-webkit-` twin). Heavy blur ONLY for the sheet, dock, and overlays.
3. **Edge:** `border: 1px solid var(--g-edge)` (`--g-edge-soft` for quiet surfaces).
4. **Specular + shadow:** `box-shadow: var(--g-shadow-sm), var(--g-spec);` The inset top highlight is mandatory; depth shadow scales with elevation (`-sm` controls and base panels, `-lg` the sheet).

**Hierarchy, not uniformity.** Vary elevation so the eye reads depth: backdrop (atmosphere) < panel < card < pill < the one bright primary. Do not make every surface the same brightness.

**Dark ground vs light ground.** The four layers hold for both; the skin supplies the right values. Dark ground: the glass is accent-tinted translucency, the top edge is a bright highlight, shadows are deep. Light ground: the glass is pearl-white translucency, the "specular" is a soft inner glow, shadows are soft and cool. If glass on a light ground looks flat, raise the white in the fill and soften the shadow; do not add a hard border.

**Atmosphere backdrop.** One fixed layer behind EVERY screen, a child of `<body>` at `z-index:-1`, painted only while the app is on screen:
- a base vertical gradient from `--g-ground-1` to `--g-ground-2`;
- a **mesh** of ~12 soft radial clouds drawn from the `--g-atm-*` hues (`filter:blur(40px) saturate(150%)`, `mix-blend-mode:screen` on dark or `multiply`/`soft-light` on light, inset -25%, a slow ~34s drift);
- a **glow** layer of a few soft halos (a gentle ~6s breathe).
- **The lead atmosphere hue is brightest and highest.** Supporting hues sit behind it; the spark hue is a small, soft accent, never dominant. Clouds meant for visible position `v%` go at mesh `16.7 + 0.666v` (the mesh is inset -25%, so off-screen clouds are wasted paint).

**Blur does not nest.** A `backdrop-filter` inside an element that already has one does nothing: the inner blur samples the already-blurred parent, so the frost reads flat and dead. Any frosted overlay (a menu, popover, sheet, or toast) that lives inside a blurred ancestor (a glass header, a glass card) must be **portaled to `<body>` on open** and positioned `fixed`, or its frost silently fails. The fix is always the same: lift the overlay out of the blurred ancestor.

**Fallbacks (required).** `@media (prefers-reduced-transparency:reduce)`: drop the blur and use a solid ground-tinted fill; it must stay fully legible. `@media (prefers-reduced-motion:reduce)`: freeze the drift and the glow.

---

## 4. Radius law

Four radii, nothing else. **Zero `border-radius:0` anywhere.**

| Token | Use |
|---|---|
| `--g-r-pill` 999px | pills, chips, segmented buttons, circular icon buttons, badges |
| `--g-r-lg` 20px | the card, the sheet, top-level panels |
| `--g-r-md` 14px | list rows, accordions, nested panels |
| `--g-r-sm` 10px | text inputs, dropdowns, thumbnails, small tool buttons, menu items |

---

## 5. Color law

- **The accent is the only UI hue.** `--g-accent` / `--g-accent-lt` / `--g-accent-deep` for actions, accents, active states, focus, and edges.
- **Atmosphere hues** appear ONLY in the backdrop mesh and glow and the one sheet rim. Never a button, panel, or text color.
- **Text:** `--g-text` primary, `--g-muted` secondary, `--g-faint` tertiary. Keep contrast legible on the ground (see section 11).
- **State:** `--g-warn` cautions, `--g-ok` success, `--g-danger` errors. These are the ONLY non-accent UI colors, and only for state. Never signal state by color alone (pair an icon or label).
- On a bright `--g-primary` fill, text and icons use `--g-on-primary`, never a plain mid-gray.

---

## 6. Type ramp (fixed) + families (skin)

The **families** come from the skin (`--g-font` for structure, `--g-body` for prose). The **ramp** below is fixed: same sizes, weights, and tracking in every build.

| Role | Size | Weight | Tracking | Case |
|---|---|---|---|---|
| hero (page / card title) | 1.32rem | 800 | .01em | none |
| title (section / panel) | 1.02rem | 700 | .02em | none |
| label (control, strong eyebrow) | .84rem | 700 | .08em | UPPER |
| body | .8rem | 400 to 600 | .02em | none |
| micro (meta, chip) | .72rem | 700 | .06em | UPPER |
| eyebrow (kicker) | .6rem | 700 | .2em | UPPER |

Tracking tokens, pick one: tight `.02em`, normal `.04em`, wide `.08em`, eyebrow `.2em`. No in-between values. If a skin's display font is already wide (a humanist sans like Inter), you may ease the UPPER tracking down one step; never widen past `.2em`.

---

## 7. Components

Build everything from these. One spec each, no one-offs.

- **Control heights.** Every glass button, pill, or input is ONE of two heights: `--g-ctrl-h` (48px) standard, `--g-ctrl-h-sm` (42px) compact rows. No one-off heights, so controls line up and read as one system.
- **Rollover (the universal glass action).** A glass control at rest is `--g-glass`; on hover or active its face fills `--g-primary` with `--g-on-primary` text, `transition .16s ease`. The accent is never a permanent per-control fill (that reads harsh); it is the rollover. `:active` adds `filter:brightness(.96)`. Put rollover under `@media (hover:hover)` so it never sticks after a touch tap.
- **Primary button / pill.** `--g-primary` fill, `--g-on-primary` text, `--g-r-pill`, `--g-ctrl-h`, `var(--g-shadow-sm), var(--g-spec)`. The ONE bright-at-rest thing in a view (a submit or confirm). Used sparingly: one per view.
- **Secondary / glass button.** `--g-glass`, `--g-text`, `--g-blur`, `--g-edge`, `--g-r-pill`, `--g-ctrl-h`, `var(--g-spec)`. Uses the universal rollover.
- **Icon button.** Circular (`--g-r-pill`, equal width and height, 44px minimum on touch) or a pill half. Glass at rest; the accent arrives on rollover. Icon-only only where the meaning is obvious.
- **Split pill.** ONE glass capsule split by a hairline `--g-edge-soft` divider into two equal icon halves (for example download left, copy right). BOTH halves are glass at rest; the accent fills only the HOVERED half. Success flashes `--g-primary` plus a 2px inset ring. Reuse the same split pill everywhere that paired action appears, identical.
- **Segmented control / tabs.** A pill track; the active segment is a brighter inset glass pill (`--g-glass-quiet`, `--g-r-md`, accent text, `--g-spec`), NEVER a square box with an underline. Hover is a faint accent wash. A count badge is a small accent `--g-r-pill` chip.
- **Page header / top bar.** The whole top chrome is glass too (it is the first thing seen). A sticky translucent bar with heavy blur so the atmosphere shows through, no bright accent border. The title sits in a rounded frosted panel (`--g-r-lg`, `--g-glass-quiet`), no heavy left-bar accent. Nav destinations are glass buttons with the accent rollover; the one primary door may be lightly accent-tinted. Keep only the doors the user needs. The title can be accent-gradient text (`background-clip:text`) carried by an inner `<span>`, never by the `h1` itself (gradient or flex on the `h1` breaks the header row). Optionally the gradient title spans the full header width with the icon row lowered beneath it.
- **Card / panel.** `--g-glass`, `--g-r-lg`, `--g-blur`, `--g-edge`, `var(--g-shadow), var(--g-spec-strong)`. The header row stays put; only the body scrolls.
- **Sheet rim.** The one draggable sheet carries ONE ~1.5px light along its top edge (inset each side: transparent, accent-light, an atmosphere hue, transparent) and a faint accent halo in its shadow. No other component gets a rim.
- **Row (list item).** `--g-r-md`, `--g-glass-quiet`, `--g-blur`. Left controls centered to the row; variable-width content (a name, a date, a count) in a RESERVED fixed width so columns never zig-zag (the no-wave law).
- **Input / dropdown.** `--g-r-sm`, `--g-glass-quiet`, a light `--g-blur`, `--g-edge-soft`; focus lifts the edge to accent. NEVER square, never a flat black box. Dropdown menus are glass panels (`--g-r-md`); options are `--g-r-sm` rows with an accent active state. Do not fall back to the browser's native `select`.
- **Accordion.** Glass row header (`--g-r-md`, min-height `--g-ctrl-h`), chevron rotates, body reveals. Ships COLLAPSED. Single-open where it is a group picker. All accordions in one build read identical: no per-item left-bar accents, just the clean all-around glass edge.
- **Media / browse card.** A glass frame (`--g-r-md`, `--g-glass-quiet`, `--g-edge-soft`, flex column, uniform height in a `repeat(auto-fill, minmax(~190px, 1fr))` grid). The image tile fills large (give photos an `aspect-ratio`, not a short fixed height), `object-fit:contain`, and the empty space is a **frosted blur of the image itself** (never a white or black bar). Then name, an uppercase micro label, then the action pill pinned to the bottom. Opens a glass lightbox (rounded frame, circular glass close and nav).
- **Card action pill.** The per-card actions (copy, copy link, download) are ONE connected glass icon pill split into equal icon segments by hairline dividers; the accent fills only the hovered segment. Icons, not word chips, never mixed per-action colors. Copy feedback is class-based (an accent flash and ring), never a text swap.
- **Variant card (colorway logic).** When one asset ships in several colors, formats, or versions, show ONE card with a selector, never a tile per file. Glossy circular color dots (the fill IS the color); the selected dot gets a ring with a gap (`outline` + `outline-offset:2px`), never a heavy halo. A format toggle (for example PNG / SVG) appears only when every variant ships both. A live sub-line names the selection. Image, download, copy, and lightbox all follow the selection.
- **Chip / badge.** `--g-r-pill`, accent fill or accent-tinted glass, micro type.
- **Warning strip.** Non-blocking. `--g-warn` (caution) or accent (tip) tinted glass row, `--g-r-md`, a round `!` icon. Lives where the user acts. Never blocks.
- **Modal / pop-out.** Floats above everything including the nav. Capped to the viewport as a flex column: the header is pinned, only the body scrolls. One unified window per item, carrying that item's full action set, so the user never menu-dives elsewhere to act on it.
- **Menu / popover (opened by a button).** A menu takes on the **glass of the button that opens it** (same fill family and tint), translucent and frosted, never a flat near-opaque box. It **portals to `<body>` on open** (see Blur does not nest) and is positioned `fixed` just under its trigger. The outside-click handler must exclude BOTH the trigger and the portaled menu. Rule: any menu inherits the control that deploys it, and lifts out of any blurred ancestor so its own frost works.

---

## 8. Layout + alignment

- **Spacing** comes from the 6-step scale (`--g-s1`..`--g-s6`). Phone gutters are `--g-s4` (16px) minimum, with safe-area insets.
- **No-wave.** In any repeated row, items line up in straight vertical columns across rows. Vertically center a row's items; give variable-width content a reserved fixed width plus tabular digits so nothing beside it shifts. Verify by measuring `getBoundingClientRect().left` (0px spread), not by eye.
- **Row lock, built in (not nudged).** A row can never stagger, at any width, in any state:
  - **Field grids (label over control):** each field is a CSS subgrid of the grid's rows, so every field in a row shares one label track and one control track. Column count comes from container queries, so columns stay wide enough that labels hold one line. Phones get one column.
  - **Card grids:** media, then a name block that reserves its lines (clamped), then selectors, then the action pill pinned to the bottom (`margin-top:auto`), cards stretched to one height.
  - **Action rows:** a CSS grid of equal columns, never a wrapping flex row that orphans one button.
- **The align gate.** Run an alignment audit (automate it) on every tab, pane, and opened accordion at 390, 768, 1024, 1366, and 2560 widths. It should flag staggered rows, control or pill drift, mismatched label line counts, ragged card heights, and wrapping rows. Ship only at 0 flags. Spot-checking one component is not an audit.
- **Best use of space.** Design wide-first for a large monitor and a tablet in landscape: a responsive multi-column glass workspace, then reflow to one stacked column at phone width. A single sparse full-width column on a big screen is a FAIL.
- **One edge line.** The header and the content share one max-width and the same gutters, so their left and right edges sit on one line (measure: 0px drift).
- **Balanced panes.** In a two-column workspace both panes stretch to one shared height (`align-items:stretch`), capped to the viewport, each scrolling inside. Never a short pane beside a tall one with empty ground under it.
- **Glanceable.** Compact by default, detail on interaction (expand, pop-out). Not a wall of text.

---

## 9. Responsive law: three tiers + orientation

Detect the tier by capability, not width alone.

- **Phone (vertical priority).** `@media (max-width:820px), (pointer:coarse) and (max-width:940px)`. A phone (portrait OR landscape) ALWAYS gets the vertical, single-column, thumb-reachable layout: a draggable multi-detent glass **sheet** plus a bottom **dock** for navigation, content stacked top to bottom. Never the two-column workspace on a phone. 44px minimum tap targets, 16px gutters, safe-area insets. Keep a JS `isPhone()` in sync with this media query so behavior and layout agree.
- **Tablet.** `@media (pointer:coarse) and (min-width:821px)`. The two-column glass workspace, tuned for touch: 44px+ targets, no hover-only affordances, generous spacing. Handle portrait (~1024) and landscape (~1366) both.
- **Desktop.** `@media (pointer:fine) and (min-width:821px)`. The two-column workspace with hover states and mouse-scale targets. A wide tier at `min-width:1900px` raises max-width and turns 2-up grids into 3-up.
- **Orientation.** Never force an orientation or show a "rotate your device" gate. A screen renders full in BOTH portrait and landscape at its tier. If a dense layout only fit one way, the layout is wrong; fix the layout, do not gate the device.

Rule of thumb: **phone = sheet + dock, one column; tablet + desktop = two-column workspace.** When in doubt on a phone, stack vertically.

---

## 10. Motion

- Sheet detents: `transform: translateY` with `cubic-bezier(.32,.72,0,1)`, ~.44s, velocity snap, a position-linked dock fade.
- Micro-interactions ~.15s (`filter`, `background`, `box-shadow`). Success is a brief accent `--g-glow` pulse, never a layout shift.
- Atmosphere drifts slowly (~34s) and the glow breathes (~6s). Everything respects `prefers-reduced-motion`.

---

## 11. Accessibility (raise the bar for data-heavy and health builds)

Glass is pretty; legibility wins every tie. A health or wellness build carries real stakes, so hold these as laws, not nice-to-haves.

- **Contrast.** Body and data text meet WCAG AA (4.5:1) against the glass as it actually renders over the atmosphere, not against a flat swatch. Large text and UI meet 3:1. On a light pearl skin this usually means darkening `--g-text` and `--g-muted`, not lightening them.
- **Never encode meaning by color alone.** State (ok, warn, danger, a reading in or out of range) always pairs the color with an icon or a word. Color-blind and low-vision users must not lose the signal.
- **Numbers and readings are first-class.** Tabular figures, enough size and weight to read at a glance, generous line height. A vital sign or a dose is not `--g-faint`.
- **Reduced transparency stays fully usable.** Under `prefers-reduced-transparency`, the solid fallback must keep every contrast ratio above. Test the whole app in that mode, not one screen.
- **Motion is optional.** Honor `prefers-reduced-motion` for the drift, the glow, and the sheet. Nothing critical should depend on an animation completing.
- **Targets and focus.** 44px minimum touch targets. Every interactive element has a visible focus ring (an accent outline with an offset), keyboard reachable in order.
- **Plain language.** Short labels, plain words, one idea per line. Do not explain the UI with paragraphs; let the affordance carry it.

---

## 12. Do / Don't

**Do:** use the tokens; keep the accent the only UI hue; give every surface an edge and a specular; vary elevation; collapse accordions by default; lead with content, one bright action per view; measure alignment (0px wave); test wide AND narrow AND a phone AND both orientations; meet contrast; keep copy plain and short.

**Don't:** `border-radius:0` or square controls; flat black (or flat white) input boxes; glass panels on a flat ground with no atmosphere behind them; an atmosphere hue as a UI fill; a second bright action competing with the primary; mixed per-action accent colors on one card; ANY left-bar accent (a colored vertical stripe or thick colored left border on a card, row, or accordion), the framework has no left-bars, use a clean all-around edge; one-off blur, gradient, radius, height, or type values; a sparse single column on a big screen; state by color alone; em dashes anywhere in copy.

---

## 13. Adopt it (per build)

1. **Pick or author a skin.** Paste one skin's `:root` and the section 2 structure `:root`. To rebrand, you only touch the skin.
2. **Lay down the atmosphere** (base gradient + mesh + glow) as ONE page-wide fixed layer behind every screen, at `z-index:-1` under all content, a child of `<body>`.
3. **Build from section 7 components.** Delete any square or flat styles and every `radius:0` as you go.
4. **Collapse to the token sets:** 4 radii, 2 heights, 2 blurs, the 6-step spacing, the section 6 ramp.
5. **Wire the three tiers** (section 9); confirm phone = sheet and dock, tablet and desktop = two columns, and both orientations render.
6. **Run the gates:** the align audit at all five widths (0 flags), then the accessibility checks in section 11.
7. **Verify live** on desktop, a tablet width, and a phone. Then ship.

**Provenance.** This system was built and shipped as "Nebula Teal" (dark, teal-led) and proven across a multi-tab operations console and a public storefront, phone to 4K. The structure here is intentionally rigid; it is what lets a reskin like "Rose Pearl" look completely different and still behave like the same, trusted product. Keep the structure, swap the skin.
