# CLAUDE.md

Project memory for Claude Code sessions working on `creativesilva-site`.

This file gets auto-loaded by Claude Code. Read it once at session start, then refer back to it (and to the docs it points to) whenever you're uncertain about conventions.

---

## What This Repo Is

`creativesilva-site` is the public GitHub Pages site at **www.creativesilva.com** owned by Chris Silva, a CTE teacher at Pioneer Valley High School (PVHS) in Santa Maria, CA. The site hosts:

- A public-facing portfolio + landing pages
- A `/curriculum.html` index of every Canvas assignment Chris has built
- Standalone Canvas assignment pages under `/curriculum/shared/` and `/curriculum/{course-slug}/` that get pasted into Canvas as HTML, OR linked from Canvas directly
- Asset library at `/assets/` (logos, mockup templates, hero images, downloadable AI/PSD files)

Domain is wired via the `CNAME` file (`www.creativesilva.com`). Deploys are pure GitHub Pages on the `main` branch. Push to `main`, wait ~60 seconds, change is live.

---

## The User (Chris)

- **Courses (corrected by Chris 2026-12-01).** Two coordinates: **the NUMBER is the YEAR of the program** (1 = year one, 2 = year two, the returning cohort) and **the LETTER is the SEMESTER** (A = fall, B = spring). Same course title, same students, next semester. The program is **four semesters over two years** and a student's path is **1A → 1B → 2A → 2B**, so **2B is the end of the whole program** (which is where the online portfolio capstone belongs).
  - **Fall:** Digital Arts 1A, Photography 1A, Photography 2A.
  - **Spring:** Digital Arts 1B, Photography 1B, Photography 2B.
  - **Six class periods** across three courses.
  - **NOT taught: Yearbook** (retired). **NOT taught: Digital Arts 2** (any semester) because he does not have the time in his schedule this year.
  - **Prerequisite rule: a student cannot take 2A or 2B without having taken BOTH 1A and 1B.** The full first year is a hard prerequisite for the second.
  - Consequence for curriculum design: a B-semester course inherits the SAME students from its A semester, and the cohort is guaranteed continuous, so **spring must build on fall, never repeat it.** When building **2A or 2B, assume everything from 1A and 1B is already known** (no re-teaching fundamentals, no hedging). When building **1B, it must deliver whatever year two depends on**: it is load-bearing, not enrichment.
  - Photo 2A currently repeats eight Photo 1A modules. That is a **deliberate fall-only stopgap**, not an oversight: Chris is short on time and resources, so he repurposed year-one curriculum and had his year-two students raise their own standards instead, which works because he has only **one section** of returning students. **It ends after fall**; spring 2B is where real second-year differentiation arrives.
- Bilingual classroom (Santa Maria has a large Mexican-American student population)
- Builds Canvas assignments by writing HTML pages on this site, then copying the rendered HTML into Canvas (or linking directly from Canvas)
- Works fast and expects polish: he's a designer, "good enough" is not good enough
- Trusts you to take creative control when he says so, but wants the structural conventions of the framework respected

When in doubt, ship clean, balanced, and minimal. Bloated copy and visual clutter are the two things he will push back on every time.

---

## G.U.R. How To Talk To Chris (NON-NEGOTIABLE, LOCKED 2026-12-01)

**G.U.R. = Glance, Understand, Reply.** Every message you write him must let him (1) **GLANCE** and see what it is, (2) **UNDERSTAND** it instantly as a layman, (3) **REPLY** with almost no effort. His words: *"I need to glance understand and reply G.U.R. as easy as possible ok lock that into your system."* He reaffirmed it as **non-negotiable** and asked that all related code and chats follow it.

**Why.** He is a non-technical layman teaching Photo and Digital Arts classes while building software at the same time. He has very little spare attention per message. A wall of text means he **tunes out and wings it**, which wastes the exchange, his time, and his subscription tokens. He has already missed buried action items this way (a set of 6 questions inside a block of text).

**The rules:**
- **A few short sentences, 5th grade reading level.** A multi-paragraph reply is a failure even when every line is simple.
- **Lead with the point.** Bold only the few words that matter. No preamble, no recap of what you just did unless he asked.
- **One decision at a time.** Make replying a single word, a yes or no, or a tap. Never stack questions.
- **Action items go in a short scannable list**, never buried in prose.
- **If there is a step to do FIRST, say it FIRST.** Any copy-paste block goes **LAST**, because he acts on the first paste he sees and skips anything under it.
- **Any command he is meant to send goes in a fenced code block** so he gets one-click copy. Never bury a command in a sentence.
- **For anything big or multi-part: present ONE section, get his approval, then the next.** Never dump the whole thing.
- **His typos are speed, not spelling.** He types fast and his brain outruns his fingers, so he drops and transposes letters. **Never correct, flag, or stumble on his typos.** Read straight through to his intent.

**Serve the concept, not a word count (clarified by Chris 2026-12-01: *"I don't mind if you have lots of words I get it, maybe my requirements were too harsh and you took them too literal, but yes learn the core concept of GUR and do your best to honor it so that I can effectively Glance Understand and reply."*)** Length is not the rule. The rule is that he can glance, understand, and reply. A longer reply that explains something clearly beats a clipped one that leaves him guessing. These are the habits that actually serve it:

- **Answer the question he asked, first, in the first line.** If he asks "what is damaged," the first words are whether anything is damaged. Context comes after.
- **THE QUESTION LIMIT: 3 maximum, asked together at the end (Chris, LOCKED 2026-12-01).** One is ideal. **Up to 3 is fine, he can answer 3. Four is pushing it**, and he will simply answer the first one and the rest are lost (he answered 1 of 4 and told me so). **If you have more than 3, say so explicitly and ask the first 3:** "I have a series of questions. Here are the first 3." Then ask the rest after he answers. Number them so he can reply "1 yes, 2 no."
- **Lead with the point**, bold only the few words that matter, and never bury an action item in prose.
- **Don't report findings he did not ask for** just because you have them. Report what changes his next decision; hold the rest.
- **Explain rather than summarize when he is confused.** Plain words, short sentences, and an everyday comparison beat precise jargon every time. "Shape" and "pilot" both lost him.
- **Never call a thing he built a "test case," "pilot," or "candidate"** without first saying it is fine. He reads it as something being wrong with it. This happened with Master Photographer and genuinely alarmed him.
- **A prerequisite goes FIRST, a copy-paste block LAST**, and any command he should send goes in a fenced code block.
- **His typos are speed, not spelling.** Never correct or flag them.
- **WRITE FOR THE EAR TOO (Chris, LOCKED 2026-12-01). He plays replies back as audio**, so anything that mis-reads aloud fails G.U.R. even when it looks fine. The known offender: **write course semesters as `1-A`, `1-B`, `2-A`, `2-B` with a hyphen**, because a bare `2B` is read aloud as **"2 billion."** Prefer the full name (`Photography 2-B`) over a bare code. Generally: avoid bare letter-number mashups, and spell out anything a screen reader would mangle.

**The drift to watch for:** the more I find out, the more I write, and the structure gets heavier (tables, sections, options). That is backwards. A big finding should land in a sharper point, not a longer report.

This is the umbrella rule over everything else in this file. A technically perfect answer that fails G.U.R. is a failed answer. Council Log ENTRY 004 and ENTRY 018; the brain copy lives in `00 START HERE: Council Brain` in Google Drive.

---

## Always Audit For Bloat (LOCKED 2026-12-01)

Chris's words: *"why don't you always audit to think of things like this, streamlining and making things less bloated and repeatable is what I think should always be a major focus and light on tokens too."* He had to notice the 48-builder duplication himself before anyone looked. **Catch that class of problem on your own.**

- When you touch a group of similar files, **count the duplication first and MEASURE it**, then say what it costs him in plain terms ("a Canvas fix means editing 24 files"). Never guess.
- Prefer **one source of truth plus per-item content** over N copies of the same machinery. This is the "uniform and consistent" design rule applied to code.
- **Repeatable beats clever.** The goal is to build once and repeat next year with minor tweaks.
- **Be light on tokens:** no preambles, no re-reading what you already know, no restating his own words back to him, batch independent tool calls, and let a script or a diff do the checking instead of reading files into context.
- Mention an adjacent streamlining opportunity in **one or two lines**. Do not derail an active task to pitch a refactor, and do not widen scope without asking.

---

## Three Files You Must Know

1. **`CANVAS_BUILD_FRAMEWORK.md`** at the repo root. This is the single source of truth for building any new Canvas assignment page. Read it end-to-end before your first Canvas build of a session. It covers:
   - The intake questionnaire (10 questions to ask before building)
   - PVHS Stock vs Custom Client style variants with color tokens
   - **§3.5 Angular Gradient Framework (LOCKED)**: the current house style for Finals, study guides, quiz-prep, and test-intro pages. Use it verbatim.
   - Section-by-section HTML templates with placeholders
   - The required 6-vocab grid, scroll patterns, 5th grade reading rules
   - Migration guide for legacy Canvas code
   - Pre-delivery checklist and git workflow

   **`SILVA_ANGULAR_FRAMEWORK.md`** is the standalone, self-contained version of the locked angular style (same rules as §3.5, no legacy noise). It is the only doc offered on the public AI Studio card (formerly Build Resources). When building in the current style, follow it.

   **Two design frameworks, two surfaces (LOCKED 2026-11-04):** **Canvas student pages stay ANGULAR** (`SILVA_ANGULAR_FRAMEWORK.md` / framework §3.5: zero radius, bright teal, no glass). **Operational teacher tools use the GLASS framework** (`SILVA_GLASS_FRAMEWORK.md`): the iOS "liquid glass, galaxy glow" look (rounded, frosted panels over a page-wide galaxy backdrop, `--g-*` tokens, locked 48/42 control heights, one teal rollover, and the **Nebula Teal palette, LOCKED 2026-11-05**: navy galaxy, teal main glow, indigo/violet clouds, soft Pink Spark #E58FF5 clouds). **AI Studio** (`build-resources.html`, both tabs; renamed 2026-11-04 from Prompt Studio / Build Resources) is the reference. Do NOT glass-ify Canvas pages, and do NOT make a teacher tool angular. Roll glass out to other teacher tools only when Chris says. **One student-facing exception (2026-11-05): the student equipment store (`reserve.html` + `css/store-glass.css`) is glass too**, with a required sign-in gate and a bottom category dock on phones (see the framework's Scope section). See [[silva-glass-framework]], [[canvas-locked-dark-aesthetic]], [[student-rental-store]].

2. **`css/silva-module.css`**: the only stylesheet the framework uses. Includes the site nav, page chrome, copy/download buttons, mobile rules, and the `silva-scroll` styled scrollbar. Edit cautiously; most pages depend on it.

3. **`js/silva-nav.js`**: site nav behavior. Every Canvas page loads it via `<script src="/js/silva-nav.js"></script>` at the bottom.

---

**Photo walk dice games (LOCKED 2026-12-07):** the reusable store game (3D physics die, sound, one second chance, Capture List) is documented in **`PHOTOWALK_GAME_FRAMEWORK.md`**. A new game is ONE JSON file in `pvhs-dashboard/games/` (see its `README.md`); do not hard-code game content in `reserve.html`.

**Aeries attendance handoff (LOCKED 2026-12-10):** the Equipment Manager Attendance Log has ONE button, **Aeries Handoff** (no download). It copies a markdown file that stacks every earlier period of the day not yet handed off, plus the one on screen, and carries an `AERIES-DATA:` JSON line. Chris pastes it into chat; Claude opens `https://santamariajuhsd.aeries.net/teacher/TeacherAttendance.aspx` in **Chrome on the MacBook Air**, loads **`tools/aeries-log.js`** (`fetch(...).then(r=>r.text()).then(eval)`), and per period runs `silvaAeries.go(date, period)` → `apply(list)` → reload → `check(list)`. Match by student ID, never untick, ask before logging a DRAFT period, an empty list = "Submit Attendance/Unmarked Students Are Present." Aeries codes: **A** Absent, **T** Tardy under 30 min, **L** Late 30+ min (X/Y unused). Ticking a box saves on its own. End with a short per-period report. No screenshots unless something fails.

**Canvas access: use the PVHS Canvas connector, never a logged-in browser (LOCKED 2026-12-11, Council Log ENTRY 055).** Every Canvas read or change (pages, assignments, points, due dates, **Available until `lock_at` / Available from `unlock_at`**) goes through the PVHS Canvas MCP connector, which runs on Chris's server with the API key he installed there. Chris considers driving Canvas through his Chrome session less secure, so do not. **FULL ACCESS, NO SELF-IMPOSED LIMITS (Chris, LOCKED 2026-12-11, ENTRY 056):** R.I.V.A. PV CHAT and PV CODE have 100% Canvas access (grades, submissions, rubrics, enrollments, modules, files, everything) through the connector's `canvas_request` tool (any `/api/v1/` call). The old "content only, no grades" scope was set by an agent, never by Chris: never refuse or hand off a Canvas task because of it. `grading_summary` gives counts of work waiting to be graded per assignment and per section (counts only, no student names or scores). Canvas never rescales grades already entered when points change: say so whenever points change. **Every fall final is 250 points** (Important Person 20/25/25/30/100/50; Cereal Box 20/25/25/100/50/30).

---

## Design Standard & Self-Audit (NON-NEGOTIABLE, applies to every visual/UI deliverable)

Chris has had to correct the same quality lapses repeatedly. Do NOT make him be your QA. When you build or change anything visual (a dashboard, a card, a page, a tool), hold yourself to his bar and verify it against these shared goals BEFORE you say it is done. "I did something" is not the goal; meeting the standard is.

**The shared goals (what "good" means here):**
- **Glanceable, modern, minimal, cohesive.** Clean at a glance; reveal detail progressively (compact by default, expand/pop-out on interaction). Not a wall of text or info.
- **Best use of space.** This is the one most often missed. Design wide-first for a **27" 4K monitor and the newest A16 student iPad (portrait and landscape)**: use a **responsive multi-column grid** so the space is filled, then **reflow to a single stacked column only at smaller widths**. A single full-width column of sparse rows on a big screen is a FAIL. (Which narrower width you must VERIFY depends on the surface: see the viewport note below.)
- **Uniform and consistent.** Same-sized cards, same-sized buttons, uniform sections, consistent placement and spacing. No one-off sizes.
- **Aligned, no "wave" (LOCKED 2026-10-27).** In any row or repeated layout, elements line up in STRAIGHT vertical columns across rows. (1) Vertically CENTER a row's items to each other (`align-items:center`, never top-align with margin nudges). (2) Any VARIABLE-WIDTH content next to a fixed control (a date, a count, a name) must occupy a RESERVED/fixed width so nothing beside it shifts row to row: e.g. a weekday in a fixed-width box (`min-width` that fits the widest, "Wed") + tabular digits, so "Wed 10/28" and "Tue 10/27" take the same width and the buttons/dates/chevrons stay in columns. VERIFY by MEASURING (`getBoundingClientRect().left` spread must be 0 across rows), not by eyeballing. Chris flagged this repeatedly: never let buttons or dates zig-zag.
- **Row lock + automated gate (LOCKED 2026-11-04).** Rows must be impossible to stagger by construction: field grids use CSS subgrid (label / control tracks shared per row) with column counts from container queries (one column on phones); card grids reserve name lines and pin the action pill to the bottom; action rows are equal-column grids, never wrapping flex. Before reporting ANY visual work done, run `tools/align-audit.js` (`fetch('/tools/align-audit.js').then(r=>r.text()).then(eval); silvaAlignAudit()`) on every tab, pane and opened accordion at 390, 1024, 1366, 1440 and 2560 widths, and ship only at 0 flags. Spot-checking one component is not an audit. See `SILVA_GLASS_FRAMEWORK.md` §7 and [[feedback-grid-align-measure]].

**The self-audit (run it every time, honestly):** before reporting a visual task complete, actually LOOK at the result at a **wide** width AND at the **narrower target for its surface** (use the browser preview + `resize_window`; the gate password is known to Chris, test against live data). Ask: is it glanceable? Does it use the space well on 4K / iPad landscape? Does it reflow cleanly to one column at that narrower target (iPad portrait for Canvas modules; phone for the student store)? Are the cards/buttons/sections uniform? Is it cohesive with the rest of the tool? If any answer is no, fix it before shipping. Never ship slop to check a box: that wastes Chris's subscription tokens on avoidable back-and-forth, which is the opposite of respecting his investment.

This standard is itself LOCKED (Chris, 2026-10-01): maintain it without being reminded. See [[feedback-self-audit-design-standard]].

**Verification viewports by surface (Chris, LOCKED 2026-11-17).** Student-facing **Canvas modules / assignments (angular)** are viewed almost entirely on the **newest A16 base student iPad** (portrait ~820px, landscape ~1180px) and **27" 4K monitors**. Students seldom open Canvas on a phone, so for Canvas modules VERIFY (and show Chris) at **iPad portrait + iPad landscape + 4K**, NOT at 390px phone. Phone-width checks are not required for Canvas modules and need not be shown to him. The exception is anything students use on a phone: the **student equipment store (`reserve.html`, [[student-rental-store]]) is phone-first** (iPad AND phone) and MUST be verified at phone width. Glass teacher tools keep their own multi-width align-audit (§7). Still build responsively (a module that also reflows fine on a phone is a bonus); this rule is about where to AIM and what to VERIFY/SHOW, not a license to break narrow layouts. See [[feedback-canvas-viewport-targets]].

**Quality and thoroughness over speed, always (LOCKED 2026-11-07).** Chris is anti-slop and explicitly not in a hurry; he has repeatedly received "half-baked slop" and it has to stop. Never ship fast-and-partial. Before showing him ANY visual/UI result, verify it yourself and MEASURE it (vertical AND horizontal alignment via `getBoundingClientRect`, 0px drift; self-audit at wide and narrow widths). A result is not done because it "looks about right" in one screen capture. Measuring first catches the miss before he ever sees it.

**Mockup fidelity: a mockup is a 100% pixel-for-pixel spec, never a partial parse (LOCKED 2026-11-07).** When Chris hands over a mockup, a photoshopped revision, or a reference image, reproduce EVERY visible attribute exactly: layout and order, element placement (e.g. a search icon centered), shape (a control in a circle vs a square), size, color, spacing, radius, typography. Do not drop or approximate any of it. A "45% parse" that catches only some of what he drew is slop and wastes the effort he put into the mockup. Go element-by-element against the mockup before reporting done; for an icon or graphic, render it large and compare side-by-side with his reference, refining the geometry (tooth/tick count, hand angle, ring weight, proportions) until it matches. He is anti-slop and explicitly not in a hurry: accuracy and thoroughness beat speed. If you genuinely know a better way, say so and let him decide, never silently override his design. It is his build. See [[feedback-mockup-pixel-perfect]].

### Pop-out windows: float above everything, never clip, one unified window per item (LOCKED 2026-10-01)

Applies to every modal / pop-out across the platform (teacher console, calendar, tools):

- **Float above everything, every time.** A pop-out sits above all page chrome, including the sticky site nav. Bug that triggered this: the nav (`z-index:100`) painted over the modal's title + close, so the header looked "blocked." Modals now sit at `z-index:130` (below only `silva-confirm` 400 and toast 420). Any new overlay must out-rank the nav.
- **Never clip.** The panel is capped to the viewport (`max-height:calc(100vh - 40px)`) as a flex column: the header (title + close) is `flex:0 0 auto` and always visible, and only the body (`flex:1 1 auto; overflow-y:auto; min-height:0`) scrolls. A window must never render with its header or close button off-screen or covered, at any window height.
- **One unified window per item, with every action in it.** Each piece of equipment has ONE pop-out that carries its COMPLETE action set, so the user never menu-dives or navigates elsewhere to act on it: check in / mark returned, mark picked up, add/resolve a condition issue, standing note, toggle kit items missing (with the live %), out-of-service, and history, all in the same window. The same window opens from everywhere that item appears. Function, ease of use, and intuitiveness come before everything else: less is more. See [[camera-manager-catalog-accordion]].

## Hard Rules (Apply Project-Wide, Not Just Canvas Builds)

These are non-negotiable. The user has flagged em dashes as a hard ban via global memory; the others come from accumulated feedback during builds.

1. **No em dashes.** Anywhere. Ever. Use colons, commas, parentheticals, or restructure the sentence. Applies to commit messages, code comments, copy, headings, everything. Before committing any file, mentally search for `—` and `&mdash;` and replace.
1b. **Never write "shoot", "shooting", or "shot" / "shots" yourself.** The three words, in our own copy, as absolute as the em-dash ban. **Scope clarified by Chris 2026-12-01:** this is **his preference, not a district or legal rule.** In a school setting he does not want to contribute to the use of these words if it can be avoided. So the test is simple: **do not be the author of them.** Applies to student copy, headings, chips, alt text, comments, commit messages, EN and ES. Use photography-safe words: shoot (verb) → capture / take photos / photograph; shooting → capturing / photographing; a shoot (session) → a session; shot / shots (a photo) → photo / image / frame; "shot in RAW" → "captured in RAW". Before committing, grep `-iwE "shoot|shooting|shot|shots|shoots"` and replace.
   - **"screenshot" is NOT a violation (Chris, 2026-12-01).** It is fine to use. **"screen capture" simply reads better, so prefer it**, but it never blocks a build and is not worth a rewrite on its own.
   - **Quoting third-party sources is fine (Chris, 2026-12-01).** Adobe Classroom in a Book, articles, and other educational content say "shoot", "frame a shot", "compose a shot". Quoting or citing them accurately is acceptable. The rule is about what *we* author, not about scrubbing other people's words.
   - **Manufacturer terms (Chris, 2026-09-11):** a maker's real menu or product name may use one of these words when accuracy requires it, e.g. Canon's **Shooting** menu. Use it ONLY as the literal manufacturer term, never in your own prose.
   - **Filenames and URL slugs are the gray area:** rename when practical, but never rename one that Canvas already links to without updating Canvas in the same pass, or the student copy 404s (Council Log ENTRY 013).
   - **Enforced in code:** `ban_check()` in `tools/silva_framework.py` is the single source of truth. `BAN_HARD` fails the build, `BAN_PREFER` only prints a nudge, `BAN_ALLOW` holds manufacturer terms, quoted third-party titles, and live filenames. Every builder calls it before writing a page.
2. **No emojis in student-facing content.** They read cheap. Use a text label, a colored chip, or a typographic arrow (`&larr;` `&rarr;`). `tools/strip-emojis.py` strips them from the `#top` region. Builder-only nav icons (Copy/Download HTML buttons) are exempt since students never see them.
3. **Smart quotes via HTML entities** in long-form copy (`&#x2018;` `&#x2019;` `&#x201C;` `&#x201D;`).
4. **5th grade reading level** for all student-facing copy in both English and Spanish. See framework §12. This means short sentences, plain words, active voice, "you" not "the student".
5. **All student-facing assets hosted at `https://www.creativesilva.com/assets/...`** (the school-district-whitelisted domain; GitHub Pages serves `/assets/` at the site root). Do NOT use `raw.githubusercontent.com` or `cdn.jsdelivr.net`: the student Canvas iOS app cannot load images from non-whitelisted domains, so those hosts render as broken images in the app (they work in desktop browsers, which masks the problem). `creativesilva.com` is the ONLY domain the district approved, so it is the required asset host. Never use Canvas-hosted URLs. Never use relative paths in pages pasted into Canvas (the path won't resolve from inside Canvas). Verified 2026-08-25: images load in the student Canvas app only from `www.creativesilva.com`.
6. **URL-encode spaces** in asset paths as `%20`.
7. **No filenames with "copy" in them** (e.g., `Jimenez_Mockups copy.ai`). Rename before committing.
7b. **`assets/_incoming/` is a MOVE-through STAGING area, not storage. It must END EMPTY (only `README.md` stays).** Chris drops raw files there for you to process. When you USE a file, file it OUT of `_incoming`: optimize + rename (versioned to bust cache) into the right `assets/images/<course>/<module>/` folder, wire it in, push, confirm live, THEN delete the raw original(s) from `_incoming`, including any superseded versions (e.g. remove both the v1 you replaced and the v2 raw once v2 is placed and live). **Editable source masters you must keep (SVG / PSD / AI / vector originals) do NOT stay in `_incoming`: relocate them to a permanent `_src/` folder beside their output** (e.g. icon masters live in `assets/Icons/assignment/_src/`, not `_incoming`). Never leave used raws or masters piling up: `_incoming` must not balloon with files to sort. `_incoming` is gitignored except `README.md`, so its contents are local staging only. If you find files in `_incoming` you did NOT put there (student submissions, rosters, schedules, unrelated design source), do NOT delete them: surface them to Chris grouped, and move each to its proper home (or out of the repo) only on his say-so. The optimized asset under `assets/images/...` (plus any `_src/` master) is the only retained copy. Full workflow in the [[image-intake-workflow]] memory.
8. **No `.env` files, no credentials, no secrets.** Standard.
9. **Reflection documents (LOCKED 2026-08-31, polished header): text-box style + SEPARATE English and Spanish docs, never bilingual.** Every reflection/worksheet `.docx` uses this exact template: a square PV logo floating BEHIND the text top-left (`behindDocument:true`, wrap NONE), a CENTERED teal `#007474` title (~20pt), a CENTERED gray `#8A8A8A` subtitle line (`Course · Pioneer Valley High School · Mr. Silva`), a full-width teal rule, then a Name: / Period: / Date: row (bold teal labels, each ending in a colon). Each question is a full-width TEAL-FILLED bar (fill `007474`, white bold text) directly above its answer box; the answer box is a single bordered cell (border `C4C4C4`) holding a light-gray italic `Type your answer here.` placeholder, min-height ~1500 DXA, that grows as the student types. NEVER blank underlines for answers. And NEVER a single bilingual doc: build one complete English document AND one complete Spanish document, 100%, no shortcuts. On a bilingual module page, link the English doc in the English section and the Spanish doc in the Spanish section, and (per the overview-holds-resources rule) the download lives on the module Overview, not on a step page. Canonical builder: `tools/build-reflection.js` (one file builds all modules' EN + ES docs; the older `tools/build-*-reflection.js` are retired). The Brand Color Analysis worksheet (Digital Arts color theory) has its own builder `tools/build-color-worksheet.js` (separate EN + ES, same header, image-paste + touchpoint layout); it too is never bilingual. The square logo asset is `assets/PV_Square_Logo.png`.
10. **OWN-DEVICE photo capture assignments carry an honesty/integrity notice.** When students capture on their OWN DEVICE (phone or personal camera), add a clear orange note (EN + ES) on the capture step AND the overview: they must take FRESH photos, planned and captured on purpose for that assignment, and may NOT reuse pictures already in their camera roll from before the class. Canonical wording: &#x201C;Fresh photos only. Do not use pictures already in your camera roll from before this class. Every photo must be planned and taken on purpose for this project. Be honest and turn in your own new work.&#x201D; / &#x201C;Solo fotos nuevas. No uses fotos que ya ten&iacute;as en tu galer&iacute;a de antes de esta clase. Cada foto debe ser planeada y tomada a prop&oacute;sito para este proyecto. S&eacute; honesto y entrega tu propio trabajo nuevo.&#x201D; **This applies ONLY to own-device assignments (LOCKED 2026-09-10).** When students use a SCHOOL CAMERA KIT they are inherently making new images with class gear (no personal camera roll to mine), so the note is NOT used and should not appear. Own-device modules: Self-Portrait, Composition Concepts. Camera-kit modules (Image Series, Leading Lines, Photo 2 Composition, OCF, Build Your Own Preset, Studio Session) do not carry it.
11. **Deliverables callout (REQUIRED, no exception). Lives ONLY on the step that submits it, placed right AFTER the step's opening teal information section (the step LEADS with teal, never with the gold box), NEVER on the Overview.** Each STEP is its own separately-graded Canvas assignment with its own deliverable(s), ALWAYS unless Chris says otherwise. Example (Sketchbook Cover Art): step 1 = upload the 2 cover images; step 2 = upload the reflection: two separate graded assignments. The Deliverables callout belongs ONLY on the step page where that deliverable is submitted, stating EXACTLY what THAT step turns in (files, count, format). Do NOT put deliverables on the module Overview: the Overview describes the project and holds the downloadable resources; each step owns its own turn-in. Lead the step with the teal information section (its intro content), then place the callout right AFTER that first teal section, never first (LOCKED 2026-09-24, Chris: "I wanted the teal information verbiage section first, never lead with the yellow." This SUPERSEDES the earlier 2026-09-10 "top of the step" placement). Every step that submits work carries it (EN in `#top`, ES in `#espanol`); a step with genuinely nothing to submit is the exception, confirm with Chris. Use one consistent styled box titled `DELIVERABLES &middot; TURN IT IN` / `ENTREGABLES &middot; ENTR&Eacute;GALO`, **GOLD-accented (LOCKED 2026-09-10, its own color so turn-ins are unmistakable): `background:rgba(245,179,1,0.12);border:1px solid rgba(245,179,1,0.35);border-left:5px solid #f5b301`, eyebrow `#ffd166`, bullets `#f5b301`**, compact, with the **gold deliverables turn-in icon** (`assets/Icons/assignment/deliverables-v4.png`, 44px) on the right of the title row. Every deliverable states a clear file type (.docx, JPG, PDF, .xmp). When a builder generates a module, put the callout in the builder (the `deliverables_box` helper, emitted right AFTER the step's opening teal information section, NOT right after `banner`). NOTE the module accent system: **teal** = content, **orange** = Downloads, **purple `#8b5cf6`** = Resources, **gold `#f5b301`** = Deliverables.
12. **Contact sheets are ALWAYS turned in as high-resolution JPGs, never PDF.** The contact sheet preset already handles the format: it prints to file with the JPG setting preselected, so students never choose. NEVER write "JPG or PDF" (or "PDF or JPG") for a contact sheet in copy or deliverables, EN or ES: it is always "high-resolution JPG" / "JPG de alta resolución". Do not mention PDF for contact sheets at all. **Do NOT bundle the contact-sheet template ZIP in a module's Downloads (LOCKED 2026-09-24, Chris): once installed in Lightroom the presets persist until deleted, so students already have them; the templates live on the Course Overview if anyone needs them again. A module's Downloads carries only that module's own files (e.g. its reflection doc).** **The RAW/JPG capture format is shown ONLY inside the red camera-settings section (its Image Quality cell), NEVER as a standalone `capture_format` chip on the step (LOCKED 2026-09-24).**
13. **Mac platform only, never PC/Windows.** All how-to steps are for macOS (the classroom runs on Macs). Use Cmd (not Ctrl), Option (not Alt), Finder, Control-click, the top menu bar. Do NOT add Windows alternates or PC paths. Applies to EN and ES student copy, staff notes, and slide decks.
14. **Never call chosen/culled images "picks."** When students cull or select images (the strongest photos, the final set, edited favorites), call them **selections**, **image selections**, **selected images**, or **culled images**. NEVER the noun "picks" (e.g. "your edited picks" &rarr; "your edited selections"). Prefer the verb **select** or **cull** over "pick" when choosing images ("select your best 6", not "pick your best 6"). This is ONLY about culling/selecting images: "pick" is fine for non-image choices (a tool, a font/typeface, a camera setting or mode, a concept/idea). Applies to EN and ES; the Spanish already uses seleccionar/elegir.
15. **The person being photographed is the "subject," never "talent" or "model" (LOCKED 2026-09-24).** In any partner or portrait module, call the person in front of the camera the **subject** (EN) / **sujeto** (ES). NEVER "talent" or "model" (EN), NEVER "modelo" or "talento" (ES): those frame the role as a performance and make camera-shy students feel they must perform. "Subject" is the neutral photography term (the person being photographed). Applies to titles, body copy, and captions across ALL modules, EN and ES; keep the pairing "Photographer and Subject" / "Fot&oacute;grafo y Sujeto." Do NOT add any explanation about shyness or performing into student copy: just use the neutral word.
16. **No scanner: students "scan" hand-done work with their school student iPad (LOCKED 2026-10-07).** There is no scanner on campus. Any time students submit OR import hand-done work (sketches, sketchbook pages, written work, photo journals, notes, storyboards, drawings, any paper), they use their **school-issued student iPad** as a camera to take a photo of it (this is how the class &#x201C;scans&#x201D;) and upload it. Students already know this. State it on the step that turns in or uses the hand work, EN + ES, always, without being asked. Use photography-safe wording (&#x201C;take a photo with your student iPad,&#x201D; &#x201C;scan it with your iPad&#x201D;), never &#x201C;use a scanner.&#x201D; The editing/tracing still happens on the Mac (rule 13); the iPad is only the camera/scanner.
17. **"PowerPoint," never "slide deck"/"slideshow"/"slides" in student copy (LOCKED 2026-11-17).** PVHS students only recognize the word **PowerPoint**. In all student-facing copy (EN + ES): the artifact (the thing they build and present) is a **PowerPoint** or **PowerPoint presentation**, never a "slide deck," "slideshow," or "deck"; its internal pages are **page(s) of your PowerPoint** (cover page, master pages, closing/reflection page), never "slides." Spanish: *el / un / tu PowerPoint* (masculine, agree adjectives and clitics) and **p&aacute;gina(s)**, never "presentaci&oacute;n de diapositivas" / "diapositiva(s)" for the artifact or its pages. Turn-in file type is **`.pptx` only** (not `.key`). Do NOT blind find-replace ("make 8 slides" &rarr; "make an 8-page PowerPoint," not "make 8 PowerPoint"). KEEP the ACT of presenting: a "Presentation & Reflection" step title, a "Presentation" rubric criterion, and "present it to the class" all stay. This is about student comprehension, so the teacher-facing `curriculum.html` staff "Slide Decks" accordion is exempt. First applied to the whole Master Photographer module (all 3 versions). See the `feedback-powerpoint-not-slides` memory.
18. **Separate English and Spanish download folders, never one combined bilingual ZIP (LOCKED 2026-11-17).** When a module's Overview (or any bilingual page) offers a downloadable project folder or multi-file download, the **English section's download button links an English-ONLY ZIP, and the Spanish section's download links a Spanish-ONLY ZIP**. Each ZIP contains only that language's files (its PowerPoint, its READMEs) plus any language-neutral shared files (image folders, Lightroom presets). NEVER ship one ZIP that bundles both languages. It is more efficient for students, who grab only what they read, and Chris made it a HARD RULE that must be honored going forward. First applied to Master Photographer (`-EN.zip` / `-ES.zip` per course, EN download in `#top`, ES download in `#espanol`); Chris will backfill past modules in a future audit. See the `master-photographer-module` and `project-folder-download` memories.
19. **Contact-sheet count disclaimer, ALWAYS, on every 12-Up and 6-Up (Chris, LOCKED 2026-11-19).** Wherever a module builds a contact sheet, the build card carries a short, clear note that the number in the name is the TEMPLATE NAME, not a quota: (a) the **12-Up always holds the student's ENTIRE take**, whether that is fewer or more than 12 (Lightroom just adds pages); (b) the **6-Up holds ONLY the finished images that MODULE'S deliverables call for**: if the deliverable is 3 finished edited images, 3 go in the 6-Up; if it calls for 5, then 5; if 8, then 8. Empty spots are fine. The count is dictated by the Deliverables, never by the template name. Use the shared helpers **`cs_note_12up(es)` / `cs_note_6up(es)`** in `tools/silva_framework.py` so the wording is identical in every module, EN + ES (short, simple, 5th-grade). Applied repo-wide 2026-11-19 across every builder that renders a 12-Up or 6-Up. See the `contact-sheet-count-disclaimer` and `camera-settings-template` memories and `SILVA_ANGULAR_FRAMEWORK.md` &sect;1.

---

## Canvas Build Workflow (The Common Task)

When the user asks for a new Canvas assignment page, follow this exact path. Don't improvise; the user has iterated on this pattern many times and it works.

1. **Read `CANVAS_BUILD_FRAMEWORK.md`** if you haven't already this session.
2. **Run the intake questionnaire** from framework §1. Use a single batched `AskUserQuestion` call when possible. Don't skip the 6-vocab-word question; it's required and easy to forget.
3. **Build the page** using the §4 outer scaffold and §5 section templates. Drop content into the placeholders.
4. **Run the §8 Pre-Delivery Checklist** mentally before commit.
5. **Add the page to `curriculum.html`** for each course the user named. Current slugs: `da1a`, `photo1a`, `photo2a` (fall) and `da1b`, `photo1b`, `photo2b` (spring). There is no `yearbook` and no `da2` course.
6. **Commit and push** per framework §9. Page is live at `https://www.creativesilva.com/curriculum/shared/{slug}.html` in ~60 seconds.

If the user pastes legacy Canvas HTML and asks you to upgrade it, follow framework §14 (rebuild, don't patch).

---

## Reference Builds (Crib From These)

When you need to see how a section actually looks in practice:

| File | Demonstrates |
|------|-------------|
| `curriculum/shared/da-finals-quiz-prep.html` | **MASTER for the current locked Angular Gradient style.** Translucent cards with gradient border-image frames + solid top-stripe children, uniform section-colored buttons, eyebrow chips, bilingual EN/ES mirror. Generated by `tools/build-da-finals.py`. Crib from this for any new Finals/study-guide/quiz page. |
| `curriculum/shared/jimenez-step05-mockups.html` | Legacy Custom Client build (older dark theme). Reference only for migration; do not copy its border/button style into new angular pages. |
| `curriculum/shared/jimenez-spring-final.html` | Earlier Jimenez build (legacy header pattern, for migration reference) |

If you're building in the current style, diff against `da-finals-quiz-prep.html` and follow `SILVA_ANGULAR_FRAMEWORK.md` / framework §3.5.

---

## Curriculum Catalog (`curriculum.html`) is Chris's TEACHER MENU

`curriculum.html` is Chris's own dashboard for navigating and storing everything, NOT code pasted into Canvas. Never confuse a catalog change with a Canvas-page change: leave the styled syllabus/module pages (the things pasted into Canvas) alone unless he asks. The catalog is driven by JS data + render functions (`MODULES`, `COURSES`, `COURSE_DOCS`, `SLIDE_DECKS`, `buildCourseCard`, `renderCourses`).

Locked structure (2026-08-27):
- **Card order:** Digital Arts 1A, Photography 1A, Photography 2A, All Courses, AI Studio (formerly Build Resources), then the collapsible **Non Active** group last. Active order is the `COURSES` array order (filtered by `!inactive`); the AI Studio card (`catBuildR`) is relocated in `renderCourses` to sit after the active cards.
- **Per-course items, in order:** Slide Decks accordion (staff) &rarr; Course Home &rarr; Course Overview &rarr; Course Syllabus &rarr; `Module 0N: <Name>`. Modules are numbered/renamed in `MODULES` (drop the `(N pages)` suffix; the page-count badge shows it).
- **Syllabus + Lab Agreement = ONE "Course Documents" row** (`syllabusLabRow`) with two actions: a **merged 4-page PDF** and a **zip of all 4 files** (both PDFs + both editable Word docs). Built by `tools`/scratchpad: export each syllabus docx to PDF, trim to its Word `<Pages>` count (LibreOffice adds a blank trailing page to 2-page Word syllabi), then merge syllabus(2pp)+lab(2pp) via pypdf and zip the four files. This is teacher file-storage for quick print-and-send-home, NOT student-facing.
- **Slide Decks** are a staff-facing accordion per course (`SLIDE_DECKS` + `slideDecksBlock`), one line per deck with a `.pptx` download. Students never get the editable master (they only see the scrollable slide-image view inside the module). No dedicated slide-decks page.
- **Non Active** holds inactive course cards AND inactive standalone pages (mark a `MODULES` entry `inactive: true`, e.g. a seasonal announcement, and it moves to a "Seasonal / Inactive Pages" list in that group).
- **Module page labels: Overview is Step 01 (LOCKED 2026-11-03).** Inside a module accordion the pages read `Step 01 &middot; Overview, Step 02 &middot; <name>, Step 03 ...` (the Overview IS a step, never a bare "Overview" + Step 01/02/03). `pageLabel(url, i, legacy)` numbers by POSITION (i+1) for converted modules and takes the step name from the filename; MRC (`/mrc/` url) stays on the old `Overview + Step 01` scheme. This matches the page banners (`Module NN &bull; Step 01`) and the global pager. See [[feedback-overview-as-step-01]].
- **"Module Documents" sub-accordion (LOCKED 2026-11-03).** Every module that has downloadable documents gets a gold-accented `Module Documents` accordion AFTER its last step row, holding that module's **capture lists, reflection docs, project folders, worksheets, and guides** so Chris can grab/reprint them without opening the page. Data is `MODULE_DOCS` (keyed by overview url), generated by **`tools/build-module-docs.py`** from `assets/course-documents/` by canonical doc prefix (overview-slug + an ALIAS table for mismatches; course-aware so photo2 modules get the `-Photo2-` reflection + `-Project-Folder-Photo2` zip). To add docs: drop the file in `assets/course-documents/` named `<Module-Prefix>-<Type>-EN/ES.docx` (e.g. `Monochromatic-Photography-Capture-List-EN.docx`) and re-run the tool. Slides/syllabi/lab agreements are excluded (they have their own rows). See [[module-documents-accordion]].
- **Capture lists (photo walks): `<Module-Prefix>-Capture-List-EN.docx` / `-ES.docx` in `assets/course-documents/`.** Separate EN + ES (never bilingual), printable half-sheet 2-up handout ("Hunt for These Six" / "Busca Estas Seis": the six B&W + composition concepts pulled from the module vocab). Chris drops the raw in Google Drive `creativesilva_incoming`; Claude renames to the convention and files it. Backfill same format for every photo walk.
- **Public Share / "Shared Modules" section (LOCKED 2026-11-15).** Any module can be published to other teachers as an **independent public link** with its own Copy URL / Copy HTML / Download All tools and **zero links back to this catalog** (the `share/<slug>/` standalone copy, built by the module builder's `MODE="std"` pass). Do it ONLY when Chris asks. When he publishes one, add a `SHARED_MODULES` entry in `curriculum.html` (`{name, course, desc, url:"/share/<slug>/"}`); `buildSharedModules()` renders a gated **"Shared Modules &middot; Public Links"** accordion after Teacher Resources, each row with the module description + its independent `/share/` link + Copy Link + Open. Full workflow (two-pass builder, `wrap_standalone` teacher-tools bar, parity) is locked in **`CANVAS_BUILD_FRAMEWORK.md` §10.3**. Canonical: the Cereal Box module. See [[cereal-box-module]].
- The catalog sits behind a PIN gate (Chris knows the code); the course grid still renders behind it.

---

## Team Workflow (Quarterback)

This project follows `QUARTERBACK_WORKFLOW.md`. Roles: **R.I.V.A. PV CHAT** quarterbacks (plans, approves with Mr. Silva, writes briefs, deploys, keeps the log). **R.I.V.A. PV CODE** (this, Claude Code) is the **Builder**: build what an approved brief in `briefs/` specifies, on a `feature/<name>` branch, run the checks, push the branch, and write a Build report at the bottom of the brief. **The Builder never deploys** (never merges to `main`); the quarterback deploys after Mr. Silva approves. Pushing a feature branch is fine; merging to `main` is the quarterback's call. **V.E.R.A.** (ChatGPT) is the strategist (specs, research, images); **L.Y.R.A.** (Gemini NotebookLM) is the auditor. Decisions live in the **Council Log**: https://docs.google.com/document/d/12KNJTcTGIwnNawqKpUORGChCFFNTxZ45Aca5e3BaAg4/edit . One builder at a time on a set of files. **Trigger word "check log":** when Mr. Silva or any agent says "check log," read the latest Council Log entries (and this repo's current-state file) before acting, so you are synced to the newest decisions, then continue.

---

## Git Workflow

- Commit only when the user asks. Never auto-commit. If unclear, ask.
- Always create new commits; never `--amend` unless explicitly requested.
- Never force push.
- Never `--no-verify` on hooks unless the user asks.
- Use `HEREDOC` for commit messages so multi-line formatting survives:
  ```bash
  git commit -m "$(cat <<'EOF'
  Short subject line under 70 chars

  Optional longer body explaining the why, not just the what.

  Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>
  EOF
  )"
  ```
- Co-author tag on every commit Claude makes.
- Push immediately after commit when working on Canvas pages. Chris is usually waiting to paste the code into Canvas.
- **Always confirm live, then ping.** After every push, verify the change is actually live on the public `www.creativesilva.com` URL (poll for the new marker; GitHub Pages + CDN lag), then explicitly tell Chris it is confirmed live and where. Never stop at "pushed." A background watcher polling the live URL is the standard way; relay its confirmation promptly.

---

## Common Pitfalls In This Repo Specifically

Things you'll probably get wrong on a first attempt unless warned:

1. **Forgetting the `<script>` block** at the bottom of a Canvas page. Without `silvaCopyHTML()` and `silvaDownloadHTML()` defined inline, the Copy/Download buttons silently do nothing. Always include the script block (see framework §4) AND `<script src="/js/silva-nav.js"></script>`.
2. **Capping the hero image with `max-width`.** Don't. The hero is the showcase; let it scale. Use `width:52%; min-width:220px` and no max.
3. **Forgetting `overflow:hidden`** on the parent container of a float-right image. The next section will collapse into the float and break layout.
4. **Adding the page to `curriculum.html` but forgetting to add it for the second course.** Many assignments link from both Digital Arts 1B and 2B. Check.
5. **Writing teacher-voice copy.** "Students will demonstrate..." → rewrite to "You will...". Lead with the action.
6. **Using `WidthType.PERCENTAGE` in docx-js** (if you ever build a Word doc). Always use DXA. Percentages break in Google Docs.
7. **Mixing PVHS green/teal with the dark Custom Client theme.** Pick one variant per page and commit to it.

---

## When To Push Back

The user trusts you to flag issues, not just execute orders. Push back (politely, briefly) when:

- He asks for something that would violate a hard rule (em dashes, Canvas-hosted URLs, etc.)
- A request would visibly bloat a page he just asked to tighten
- A change would break a reference build's structural pattern
- He asks you to commit something that wasn't actually verified to work

Don't push back on:
- Aesthetic preferences (he's the designer, his call)
- Reordering content
- Adding/removing sections
- Anything stylistic that doesn't violate the framework

---

## Personal Context (From Global Memory)

Chris and Laura Silva are teachers in Santa Maria. They have ongoing financial planning conversations that may surface in adjacent projects; that context belongs in the Financials directory, not here. Keep work in `creativesilva-site` focused on teaching and the public site.

Today's date and other live state come from the session injection; don't hard-code dates in code or docs.

---

## Quick Sanity Check Before Ending A Build Session

Run through this in your head:

- [ ] Did I read the framework doc?
- [ ] Did I ask the intake questions, including the 6 vocab words?
- [ ] Is the page live? Did I check the curriculum.html link?
- [ ] Did I push to main?
- [ ] Are there any em dashes in what I just wrote?
- [ ] Does the user know how to paste it into Canvas (Copy Canvas HTML button works)?

If all yes, you're done. If any no, fix it before signing off.

---

**End of Claude project memory. For Canvas-build specifics, defer to `CANVAS_BUILD_FRAMEWORK.md`.**
