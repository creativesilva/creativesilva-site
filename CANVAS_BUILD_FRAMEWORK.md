# Canvas Build Framework

A repeatable, foolproof spec for building Silva-module Canvas assignment pages on `creativesilva-site`. Any AI agent (or human) following this doc should be able to ship a new, polished, bilingual-ready assignment page from a 60-second intake.

**Author:** Chris Silva
**Last updated:** 2026-05-26
**Reference build:** `curriculum/shared/jimenez-step05-mockups.html`

---

## 0. How to Use This Doc

> **Scope note (LOCKED 2026-11-04):** this doc governs **Canvas student pages**, which stay **ANGULAR** (zero radius, bright teal, no glass). It does NOT govern **operational teacher tools** (AI Studio / `build-resources.html`, the teacher portal, Equipment Manager), which use the separate **Silva Glass framework** (`SILVA_GLASS_FRAMEWORK.md`: rounded liquid-glass panels over a page-wide galaxy backdrop). Never glass-ify a Canvas page; never make a teacher tool angular.

When the user says "build a new Canvas assignment" (or similar):

1. **Read this doc end-to-end first.**
2. **Ask the intake questions in §1.** Do NOT start building until all answers are collected.
3. **Pick the style variant** (§2: PVHS Stock or §3: Custom Client) from the answers.
4. **Build the page** following the section templates in §4 in the exact order listed.
5. **Run the pre-delivery checklist in §7** before committing.
6. **Commit and push** following §8.

**Hard rules** (apply to every build, no exceptions):
- **Every assignment page includes the full top nav** with breadcrumb, `silva-dots` (module step circles), `silva-step-nav` (prev/next within the module), `silva-nav-div` separator, and Copy/Download Canvas HTML buttons. The hamburger menu and global prev/next arrows are auto-injected by `silva-nav.js`. **Every new page must also be added to the `SEQUENCE` array in `js/silva-nav.js`** so the global prev/next arrows wrap correctly.
- **Every page that uses AI-generated imagery includes the AI Image Disclaimer footer** at the bottom of both EN and ES language sections (see §16).
- No em dashes anywhere. Use colons, commas, or restructure the sentence.
- All images and downloadable files hosted at `raw.githubusercontent.com/creativesilva/creativesilva-site/main/assets/...` (never Canvas-hosted URLs, never relative paths).
- URL-encode spaces in asset paths as `%20`.
- Use smart quotes via HTML entities (`&#x2018;` `&#x2019;` `&#x201C;` `&#x201D;`) in copy.
- Page must include the copy/download script block AND the `<script src="/js/silva-nav.js">` tag.
- **All student-facing copy written at 5th grade reading level** in both English and Spanish (see §12).
- **Every Overview card includes exactly 6 vocabulary words** as a responsive grid (3 across × 2 rows on wide, collapses on narrow), with kid-friendly definitions (see §5.B).
- **Long sections must have a visible scroll affordance** (vertical scroll box with "scroll for more" hint and bottom fade, OR horizontal scroll with swipe hint, depending on content type — see §13).
- **Cards stay under ~60 words.** If longer, split into two cards. Anti-bloat is a hard rule.

---

## 1. Intake Questionnaire (Ask Before Building)

Always ask these as a single batched `AskUserQuestion` call when possible. Skip a question only if the answer is unambiguous from the user's opening message.

**Q1. Assignment title and project context.**
What's the assignment called and what project/client does it belong to?
*Example: "Step 05: Brand Mockups for Jimenez Mobile Detailing Spring Final"*

**Q2. Course(s) it belongs to.**
Which course(s) on `curriculum.html` should link to this page?
Options: Digital Arts 1B, Digital Arts 2B, Photo 1, Photo 2, Yearbook, Other.

**Q3. Style variant.**
Stock PVHS theme (clean white/green/teal school colors) or Custom Client theme (dark + brand accent colors)?

**Q4. (If Custom) Brand color palette.**
Provide three hex codes: primary background tone, accent color, secondary accent. *Example for Jimenez: bg `#080808` + navy `#0b2948`, accent `#5f8fbf`, label `#9ecbff`.*

**Q5. Bilingual?**
English only, or English + Spanish (mirrored sections with anchor toggle)?

**Q6. Hero / overview float-right image.**
Filename in `/assets/` (or will the user provide one)? This is the wide image that sits to the right of the "What You Are Building" overview text.

**Q7. Step card count and titles.**
Roughly how many step-by-step cards? List rough titles if known (typical range: 6 to 12). Cards live in a scroll box so quantity doesn't bloat the page.

**Q8. Downloadable project file?**
Is there an `.ai`, `.psd`, `.pdf`, or template file students need to download? If yes, the file must be hosted under `/assets/` (no spaces, no "copy" in filename).

**Q9. Submission format.**
What does the student submit to Canvas? *Example: "5-page PDF (one per artboard)", "PSD file + JPG export", "Link to Behance post".*

**Q10. Previous/next step reference?**
Does this assignment reference a previous step (e.g., "In Step 04 you built...") or set up a next step (e.g., "In Step 06 you will...")? Capture both if applicable.

**Optional Q11.** Any special sub-sections to include? (e.g., Google Image Search tips, video embeds, rubric table, glossary). Default = none.

---

## 2. Style Variant A: PVHS Stock

Use when the assignment is generic school content (not tied to a specific client brand).

### Color tokens
```
--page-bg:        #ffffff
--page-text:      #0e2a30
--header-grad:    linear-gradient(135deg, #003e3e 0%, #007474 50%, #1f7a5a 100%)
--header-text:    #ffffff
--accent-primary: #007474   /* dark teal — PVHS brand */
--accent-soft:    #c8e6e0   /* light teal wash */
--card-bg:        #f5fbfa
--card-border:    #cfe6df
--orange-steps:   #007474   /* keep teal for steps too; or use #b97a00 amber */
--meta-label:     #007474
```

### Header look
- Solid teal gradient bar with white text.
- PV logo on left at `min(90px,15vw)`.
- Centered breadcrumb in white at 14pt bold: `Course · Project · Step XX`.
- Title in white at 22pt bold below the breadcrumb.
- Language toggle (if bilingual) right side as a white pill.

### Section accents
- Use teal `#007474` for left-borders and label text everywhere the Jimenez build uses `#5f8fbf` / `#FF6B1A`.

---

## 3. Style Variant B: Custom Client Brand

Use when the assignment is tied to a specific client mockup project (Jimenez Mobile Detailing, Estrella Boutique, etc.). This is the **dark theme** pattern proven in `jimenez-step05-mockups.html`.

### Color tokens (Jimenez example, swap per client)
```
--page-bg:        #080808   /* near-black canvas */
--page-text:      #ffffff
--header-grad:    linear-gradient(135deg, #000000 0%, #1c1c1c 45%, #0b2948 100%)
--header-border:  rgba(255,255,255,0.08)
--accent-primary: #5f8fbf   /* client accent — used on overview left-border */
--accent-label:   #9ecbff   /* lighter version of accent — used for small blue labels */
--orange-steps:   #FF6B1A   /* always orange for step section regardless of client */
--orange-soft:    rgba(255,107,26,0.22)
--card-bg-sub:    rgba(0,0,0,0.28)
--text-body:      rgba(255,255,255,0.88)
--text-soft:      rgba(255,255,255,0.82)
```

### Header look
- Dark gradient bar, single compact row.
- PV logo on left at `min(90px,15vw)`.
- Centered breadcrumb in `#9ecbff` 14pt bold: `Client Name · Project · Step XX`.
- Title in white at 22pt bold below the breadcrumb.
- Language toggle right as white pill.

### Section colors by purpose
| Section | Left border | Label color | Background |
|--------|------------|-------------|-----------|
| Overview / hero | `#5f8fbf` (accent) | `#9ecbff` | white wash on dark |
| How to Complete (steps) | `#FF6B1A` | `#ff6b1a` | orange wash |
| Step sub-cards | `#FF6B1A` (4px) | `#ff6b1a` | `rgba(0,0,0,0.28)` |
| Project file download | `#5f8fbf` | `#9ecbff` | white wash |
| What to Submit | `#FF6B1A` | `#ffb27c` | orange wash |
| Tips / callout boxes | `#9ecbff` | `#9ecbff` | dark navy wash |

---

## 3.5 Angular Gradient Framework (Finals / Study Guide style) — LOCKED

Approved master reference page: `curriculum/shared/da-finals-quiz-prep.html`.
Generator: `tools/build-da-finals.py` (run with `python3` to regenerate).
This is the house style for Finals study guides, quiz-prep, and test-intro
pages. Use it verbatim. Do not improvise new border or button treatments.

### Palette tokens
```
Teal   solid #00b8b8   dim rgba(0,184,184,0.08)   eyebrow #80e0e0   tint linear-gradient(180deg,rgba(0,116,116,0.10) 0%,rgba(0,116,116,0.03) 100%)
Orange solid #FF6B1A   dim rgba(255,107,26,0.08)  eyebrow #ffb27c   tint linear-gradient(180deg,rgba(255,107,26,0.16) 0%,rgba(255,107,26,0.04) 100%)
Cyan   solid #00c2ff   dim rgba(0,194,255,0.08)   eyebrow #7dd3fc   tint linear-gradient(180deg,rgba(0,194,255,0.16) 0%,rgba(0,194,255,0.04) 100%)
Red    solid #E62429   dim rgba(230,36,41,0.08)   eyebrow #ffb3b6
```

### Card borders — THE CRITICAL RULE
Cards stay **translucent** so the PV watermark shows through. The accent
frame is a diagonal gradient on the card itself; the bright solid top
stripe is a thin child div pulled flush to the top with negative margins.

DO NOT use a colored background wrapper to fake the frame — a bright
wrapper bleeds through the translucent card and floods it. DO NOT use
`border-image` slice `0 1 1 1` to keep a solid top — an active
border-image suppresses the solid `border-top-color`, so the top edge
renders invisible. Both were tried and both failed. The recipe below is
the one that works.

Outer section card (2px frame, 4px solid top stripe):
```html
<div style="background:<TINT>;border:2px solid transparent;border-image:linear-gradient(135deg,<SOLID> 0%,<DIM> 100%) 1;padding:30px;margin-bottom:24px;position:relative;overflow:hidden;">
  <div style="height:4px;background:<SOLID>;margin:-30px -30px 24px -30px;"></div>
  ...content...
</div>
```

Inner tile (1px frame, 3px solid top stripe):
```html
<div style="background:<WEDGE-OR-TINT>;border:1px solid transparent;border-image:linear-gradient(135deg,<SOLID> 0%,<DIM> 100%) 1;padding:20px 22px 24px;position:relative;overflow:hidden;">
  <div style="height:3px;background:<SOLID>;margin:-20px -22px 12px -22px;"></div>
  ...content...
</div>
```
The stripe child's negative margins must equal the card's top/left/right
padding so it sits flush to the inner border edge. Inner-tile wedge
background (optional accent): `linear-gradient(135deg,<accent 0.14> 0%,<accent 0.14> 10%,rgba(0,0,0,0.32) 10%,rgba(0,0,0,0.32) 100%)`.

No corner triangles on this style. They were removed.

### Buttons — THE FRAMEWORK RULE
Every button on every page is identical except the top accent color.
```html
<a href="<URL>" style="background:rgba(255,255,255,0.92);color:#003838;text-decoration:none;padding:7px 16px;display:inline-block;font-size:11pt;white-space:nowrap;border-top:2px solid <SECTION-ACCENT>;"><strong><LABEL></strong></a>
```
- Gray base `rgba(255,255,255,0.92)`, text `#003838`, padding `7px 16px`, `11pt`.
- The 2px top accent bar = the SOLID color of the section the button sits in.
  Toggle in the teal banner -> teal bar. Download in an orange section -> orange bar.
- Add `download=""` for file downloads.

### Eyebrow chip
```html
<div style="display:inline-block;background:rgba(0,0,0,0.40);border-left:3px solid <SOLID>;padding:5px 12px 5px 10px;font-family:Arial,sans-serif;font-size:10pt;letter-spacing:0.22em;color:<EYEBROW>;text-transform:uppercase;margin-bottom:12px;"><strong>LABEL / NN</strong></div>
```
Hairline divider under each card title: `<div style="height:2px;background:<SOLID>;width:60px;margin-bottom:22px;"></div>` (32px wide on inner tiles).

### Chip numbering
Number the main narrative sections sequentially: `WELCOME / 01`,
`TEST FORMAT / 02`, `STUDY / 03`, ... and the closing/download card
continues that count. Grouped repeating sections get their own
`XX / total` series (e.g. categories run `CATEGORY 01 / 08` ... `08 / 08`).

### Bilingual mirror — STANDING RULE
All Canvas content is bilingual: full English block first, then a full
Spanish mirror below the `#espanol` anchor. English-only ONLY when the
user explicitly says so. Banner language toggle swaps
`Clic para Español` (EN side) / `Back to English` (ES side).

---

## 4. Page Structure (Order Matters)

Every Canvas assignment page is built in this exact section order. The outer wrapper, nav, and script blocks are fixed. The inner section blocks repeat per language (EN, then ES if bilingual).

### Outer structure (always identical)
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{Assignment Title} — {Project Name}</title>
  <style>:root { --course-accent: {ACCENT_HEX}; }</style>
  <link rel="stylesheet" href="/css/silva-module.css" />
</head>
<body>

  <!-- SITE NAV (fixed, do not edit per assignment except breadcrumb text) -->
  <nav class="silva-nav" aria-label="Module navigation">
    <div class="silva-nav-inner">
      <div class="silva-breadcrumb">
        <a href="/curriculum.html">Curriculum</a>
        <span class="bc-sep">›</span>
        <a href="/curriculum.html" class="bc-hide-sm">{Course}</a>
        <span class="bc-sep bc-hide-sm">›</span>
        <a href="/curriculum.html" class="bc-hide-sm">{Project}</a>
        <span class="bc-sep bc-hide-sm">›</span>
        <span class="bc-current">{Step Short}</span>
      </div>
      <div class="silva-nav-spacer"></div>
      <button class="silva-copy-btn" onclick="silvaCopyHTML()">&#128203; Copy Canvas HTML</button>
      <button class="silva-download-btn" onclick="silvaDownloadHTML()">&#128229; Download HTML</button>
    </div>
  </nav>

  <div class="silva-page">
  <div id="silva-module-content">

  <!-- THIS DIV IS WHAT GETS COPIED TO CANVAS -->
  <div id="top" style="width:100%;margin:0 auto;font-family:Arial,sans-serif;color:#ffffff;background:{PAGE_BG};border-radius:30px;overflow:hidden;">

    <!-- ENGLISH SECTION -->
    <div style="padding:28px 28px 40px;">
      {SECTIONS A through F in order}
    </div><!-- /English padding -->

    <!-- SPANISH SECTION (only if bilingual) -->
    <div id="espanol" style="padding:28px 28px 40px;border-top:2px solid rgba(255,255,255,0.10);">
      {SECTIONS A through F translated, in same order}
    </div><!-- /espanol -->

  </div><!-- /top -->

  </div>
  </div>

  <!-- COPY/DOWNLOAD SCRIPT (do not modify, just change download filename) -->
  <script>
    function silvaCopyHTML() {
      const el = document.getElementById('top');
      const html = el.outerHTML;
      navigator.clipboard.writeText(html).then(function() {
        var btn = document.querySelector('.silva-copy-btn');
        btn.textContent = '✓ Copied to clipboard!';
        btn.classList.add('copied');
        setTimeout(function() {
          btn.innerHTML = '&#128203; Copy Canvas HTML';
          btn.classList.remove('copied');
        }, 2500);
      }).catch(function() {
        alert('Copy failed. Try selecting the page source manually.');
      });
    }
    function silvaDownloadHTML() {
      var el = document.getElementById('top');
      var html = el.outerHTML;
      var blob = new Blob([html], { type: 'text/html' });
      var url = URL.createObjectURL(blob);
      var a = document.createElement('a');
      a.href = url;
      a.download = '{slug}-canvas.html';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }
  </script>
  <script src="/js/silva-nav.js"></script>

</body>
</html>
```

### Sections A through F (build in this order inside each language block)

**A. Title Card (wide landscape header, ~16:6 ratio)**
**B. Overview Card (float-right hero image)**
**C. Project File Download Card (only if Q8 = yes)**
**D. Tips / Resources Card (only if Q11 includes any)**
**E. How to Complete (orange section, step cards inside scroll box)**
**F. What to Submit Card**

---

## 5. Section Templates (Copy-Paste with Substitution)

Variables in `{CURLY_BRACES}` get swapped per assignment. Hex codes shown are for the **Custom Client (Jimenez)** variant; swap to PVHS Stock tokens from §2 if that's the chosen variant.

### A. Title Card (wide landscape header)
The header is intentionally wide and shallow (roughly 16:6 proportions). One row, no wasted vertical space.

```html
<div style="background:linear-gradient(135deg,#000000 0%,#1c1c1c 45%,#0b2948 100%);border:1px solid rgba(255,255,255,0.08);border-radius:20px;padding:16px 24px;margin-bottom:24px;">
  <div style="display:flex;align-items:center;gap:16px;">
    <img src="https://raw.githubusercontent.com/creativesilva/creativesilva-site/main/assets/PV%20LOGO%20NEW.png"
         alt="Pioneer Valley High School Logo"
         style="width:min(90px,15vw);height:auto;flex-shrink:0;" />
    <div style="flex:1;text-align:center;">
      <div style="margin-bottom:6px;"><span style="font-size:14pt;color:#9ecbff;"><strong>{CLIENT_OR_COURSE} &nbsp;&bull;&nbsp; {PROJECT} &nbsp;&bull;&nbsp; Step {NN}</strong></span></div>
      <div style="color:#ffffff;font-size:22pt;font-weight:700;line-height:1.1;"><strong>{ASSIGNMENT_TITLE}</strong></div>
    </div>
    <div style="flex-shrink:0;">
      <a href="#espanol" style="background:rgba(255,255,255,0.92);color:#0b2948;text-decoration:none;padding:7px 16px;border-radius:999px;display:inline-block;font-size:11pt;white-space:nowrap;"><strong>Clic para Espa&ntilde;ol</strong></a>
    </div>
  </div>
</div>
```

For Spanish mirror, swap the breadcrumb text + title and change `href="#espanol"` to `href="#top"` and link label to `Back to English`.

### B. Overview Card (float-right hero image + required vocab grid)
The hero image is the showcase. Width 52%, no max-width cap, strong shadow. The Overview card MUST end with a 6-word vocabulary grid.

```html
<div style="background:linear-gradient(180deg,rgba(255,255,255,0.08) 0%,rgba(255,255,255,0.04) 100%);border:1px solid rgba(255,255,255,0.08);border-left:6px solid #5f8fbf;border-radius:24px;padding:30px;margin-bottom:24px;overflow:hidden;">
  <img src="https://raw.githubusercontent.com/creativesilva/creativesilva-site/main/assets/{HERO_IMAGE_FILENAME}"
       alt="{HERO_ALT_TEXT}"
       style="float:right;width:52%;min-width:220px;height:auto;border-radius:20px;margin:0 0 22px 30px;border:1px solid rgba(255,255,255,0.18);box-shadow:0 8px 40px rgba(0,0,0,0.6);" />
  <div style="margin-bottom:8px;"><span style="font-size:14pt;color:#9ecbff;"><strong>Step {NN} Overview</strong></span></div>
  <div style="margin-bottom:14px;"><span style="font-size:18pt;color:#ffffff;"><strong>What You Are Building</strong></span></div>
  <div style="margin-bottom:14px;line-height:1.7;"><span style="font-size:14pt;color:rgba(255,255,255,0.88);">{OVERVIEW_PARAGRAPH_1}</span></div>
  <div style="margin-bottom:14px;line-height:1.7;"><span style="font-size:14pt;color:rgba(255,255,255,0.88);">{OVERVIEW_PARAGRAPH_2}</span></div>
  <div style="margin-bottom:22px;line-height:1.7;"><span style="font-size:14pt;color:rgba(255,255,255,0.88);">{OVERVIEW_PARAGRAPH_3}</span></div>

  <!-- Clear the float before the vocab grid so it sits full-width below -->
  <div style="clear:both;"></div>

  <!-- VOCABULARY GRID: exactly 6 cards, 3 across on wide screens, responsive collapse -->
  <div style="margin-bottom:10px;"><span style="font-size:14pt;color:#9ecbff;"><strong>Vocabulary You Will Use</strong></span></div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;">
    <div style="background:rgba(0,0,0,0.32);border:1px solid rgba(95,143,191,0.28);border-left:3px solid #5f8fbf;border-radius:12px;padding:14px 16px;">
      <div style="color:#9ecbff;font-size:13pt;margin-bottom:4px;"><strong>{WORD_1}</strong></div>
      <div style="color:rgba(255,255,255,0.88);font-size:11pt;line-height:1.5;">{KID_FRIENDLY_DEF_1}</div>
    </div>
    <div style="background:rgba(0,0,0,0.32);border:1px solid rgba(95,143,191,0.28);border-left:3px solid #5f8fbf;border-radius:12px;padding:14px 16px;">
      <div style="color:#9ecbff;font-size:13pt;margin-bottom:4px;"><strong>{WORD_2}</strong></div>
      <div style="color:rgba(255,255,255,0.88);font-size:11pt;line-height:1.5;">{KID_FRIENDLY_DEF_2}</div>
    </div>
    <div style="background:rgba(0,0,0,0.32);border:1px solid rgba(95,143,191,0.28);border-left:3px solid #5f8fbf;border-radius:12px;padding:14px 16px;">
      <div style="color:#9ecbff;font-size:13pt;margin-bottom:4px;"><strong>{WORD_3}</strong></div>
      <div style="color:rgba(255,255,255,0.88);font-size:11pt;line-height:1.5;">{KID_FRIENDLY_DEF_3}</div>
    </div>
    <div style="background:rgba(0,0,0,0.32);border:1px solid rgba(95,143,191,0.28);border-left:3px solid #5f8fbf;border-radius:12px;padding:14px 16px;">
      <div style="color:#9ecbff;font-size:13pt;margin-bottom:4px;"><strong>{WORD_4}</strong></div>
      <div style="color:rgba(255,255,255,0.88);font-size:11pt;line-height:1.5;">{KID_FRIENDLY_DEF_4}</div>
    </div>
    <div style="background:rgba(0,0,0,0.32);border:1px solid rgba(95,143,191,0.28);border-left:3px solid #5f8fbf;border-radius:12px;padding:14px 16px;">
      <div style="color:#9ecbff;font-size:13pt;margin-bottom:4px;"><strong>{WORD_5}</strong></div>
      <div style="color:rgba(255,255,255,0.88);font-size:11pt;line-height:1.5;">{KID_FRIENDLY_DEF_5}</div>
    </div>
    <div style="background:rgba(0,0,0,0.32);border:1px solid rgba(95,143,191,0.28);border-left:3px solid #5f8fbf;border-radius:12px;padding:14px 16px;">
      <div style="color:#9ecbff;font-size:13pt;margin-bottom:4px;"><strong>{WORD_6}</strong></div>
      <div style="color:rgba(255,255,255,0.88);font-size:11pt;line-height:1.5;">{KID_FRIENDLY_DEF_6}</div>
    </div>
  </div>
</div>
```

**Float-right rules:**
- Width as percentage (52%), `min-width:220px`, NO `max-width`. This makes it scale with the browser, never get cropped, never get tiny.
- Always add `box-shadow:0 8px 40px rgba(0,0,0,0.6)` for impact.
- Parent container needs `overflow:hidden` to clear the float.
- Margin `0 0 22px 30px` keeps body text from hugging the image.
- Add `<div style="clear:both;"></div>` between body paragraphs and the vocab grid so the grid sits full-width below the image, not wrapped beside it.

**Vocabulary grid rules:**
- Exactly **6 words**. Not 4, not 8. Six fills two clean rows of three on wide screens and gracefully collapses to 2x3 or 1x6 on narrow.
- Words must be drawn from the content of this specific module (terms students will actually encounter in the steps below).
- Definitions: under 15 words, 5th grade reading level, plain English. Skip the dictionary-style "n." or pronunciation guides.
- For Spanish mirror, label becomes `Vocabulario Que Vas a Usar` and definitions translated to 5th grade Spanish (see §12).
- The `repeat(auto-fit, minmax(180px, 1fr))` grid is responsive: 3 cols on desktop, 2 cols on tablet, 1 col on phone. No media queries needed.

### C. Project File Download Card (optional)

**Separate EN / ES download folders, never one combined bilingual ZIP (LOCKED 2026-11-17).** When a module offers a downloadable project folder (or any multi-file download) and the page is bilingual, the **English section's download links an English-only ZIP and the Spanish section's download links a Spanish-only ZIP**. Each ZIP holds only that language's files (its PowerPoint, its READMEs) plus any language-neutral shared files (image folders, Lightroom presets). Do NOT ship one ZIP that bundles both languages. It is more efficient for students (they grab only what they read) and is a HARD RULE. Canonical: Master Photographer (`Master-Photographer-Photo-N-Project-Folder-EN.zip` / `-ES.zip`). See [[project-folder-download]], [[master-photographer-module]].

```html
<div style="background:linear-gradient(180deg,rgba(255,255,255,0.08) 0%,rgba(255,255,255,0.04) 100%);border:1px solid rgba(255,255,255,0.08);border-left:6px solid #5f8fbf;border-radius:24px;padding:24px 30px;margin-bottom:24px;">
  <div style="margin-bottom:8px;"><span style="font-size:14pt;color:#9ecbff;"><strong>Project File</strong></span></div>
  <div style="margin-bottom:14px;"><span style="font-size:18pt;color:#ffffff;"><strong>{TEMPLATE_DISPLAY_NAME}</strong></span></div>
  <div style="margin-bottom:18px;line-height:1.7;"><span style="font-size:13pt;color:rgba(255,255,255,0.88);">{ONE_SENTENCE_DESCRIPTION}</span></div>
  <a href="https://raw.githubusercontent.com/creativesilva/creativesilva-site/main/assets/{TEMPLATE_FILENAME}"
     style="display:inline-block;background:#5f8fbf;color:#ffffff;text-decoration:none;padding:12px 22px;border-radius:999px;font-size:13pt;"><strong>&#11015; Download {TEMPLATE_FILENAME}</strong></a>
</div>
```

### D. Tips / Resources Card (optional)
For things like Google Image Search tips, glossary, video embed. Use the same accent treatment as the Overview card.

**Consolidate purple Resources into ONE section (LOCKED 2026-09-30, Chris).** Never split a module's resources into two or more purple sections spread across the page. The slide deck, Key Words / vocab, and any reference links go TOGETHER in a SINGLE purple Resources section, slide deck FIRST, then Key Words below. Keep the section together (place it after the teal content cards, before `next_up`), never scatter purple cards between teal ones. Builder: one local `module_resources(es)` returning a single `resources_card`. Full recipe in `SILVA_ANGULAR_FRAMEWORK.md` (&sect;3.5 accent cohesion).

### D2. Course Resources page (course-level) — LOCKED 2026-09-26
A distinct page type, separate from the Course Overview. **Keep the locked TEAL framework** (`#00b8b8`): the PV-logo header/title banner, the page background, the `silva-langbar` Spanish accordion, and the nav stay teal exactly like every other page. **NEVER recolor the teal chrome/header** (it is locked and documented; Chris was very disappointed when it was made purple). Purple (`#8b5cf6`, header text/card titles `#c4b5fd`, icons `resources-v1.png` / `design-purple-v1.png`, buttons SOLID `#8b5cf6` with white text, like the orange download buttons but purple) applies **ONLY to the resource content sections/cards/buttons**, exactly how a purple Resources section sits inside an otherwise-teal module page. If unsure how much to make purple, ASK. Keyed by URL as a standalone cross-course group in `silva-nav.js`, and a `Course Resources` row in `curriculum.html` MODULES right after `Course Syllabus`.
- **Photography shares ONE page:** `curriculum/shared/photo-course-resources.html` for Photo 1A + 1B + 2A. Digital Arts has its own: `curriculum/shared/digarts1a-course-resources.html`. Content differs per subject; framework/function identical.
- **Slide decks here = OVERVIEW / CONCEPT decks only**, linked as PDFs that open in a new tab so Chris can pull/swap them. Lesson-STEP / project decks (e.g. Live Stream, Build Your Own Preset, Image Series import) stay on their module pages, never on Resources.
- Retire a superseded per-course resources file as a redirect to the shared page. Reference build: `curriculum/shared/digarts1a-course-resources.html`.

### E. How to Complete (orange section, scroll-boxed step cards)

Long instruction lists use the visible-affordance vertical scroll pattern from §13. The "Scroll for more" hint + bottom gradient fade work even in Canvas (where custom scrollbar styling is stripped).

```html
<div style="background:linear-gradient(180deg,rgba(255,107,26,0.22) 0%,rgba(255,107,26,0.08) 100%);border:1px solid rgba(255,107,26,0.3);border-left:6px solid #FF6B1A;border-radius:24px;padding:30px;margin-bottom:24px;">
  <div style="margin-bottom:8px;"><span style="font-size:14pt;color:#ff6b1a;"><strong>How to Complete Step {NN}</strong></span></div>
  <div style="margin-bottom:10px;"><span style="font-size:18pt;color:#ffffff;"><strong>Step-by-Step Instructions</strong></span></div>

  <!-- Scroll affordance: tells students there's more inside -->
  <div style="font-size:11pt;color:#ffb27c;margin-bottom:8px;opacity:0.85;">&#8595; Scroll inside the box to see all {N} steps</div>

  <!-- Scroll box with visible border and bottom-fade gradient for "more below" cue -->
  <div class="silva-scroll" style="max-height:480px;overflow-y:auto;padding:12px 14px 18px;border:1px solid rgba(255,107,26,0.18);border-radius:14px;background:linear-gradient(to bottom, rgba(0,0,0,0.18) 0%, rgba(0,0,0,0.18) 88%, rgba(255,107,26,0.18) 100%);">

    <!-- REPEAT THIS CARD PER STEP. Keep body under 60 words. -->
    <div style="background:rgba(0,0,0,0.32);border:1px solid rgba(255,107,26,0.2);border-left:4px solid #FF6B1A;border-radius:14px;padding:16px 18px;margin-bottom:12px;">
      <div style="margin-bottom:6px;"><span style="font-size:14pt;color:#ff6b1a;"><strong>{NN}. {STEP_TITLE}</strong></span></div>
      <div style="line-height:1.65;"><span style="font-size:13pt;color:rgba(255,255,255,0.90);">{STEP_BODY}</span></div>
    </div>

    <!-- last card uses margin-bottom:0 instead of 12px -->

  </div><!-- /silva-scroll -->
</div>
```

**Step card rules:**
- Number cards as `01.`, `02.`, `03.` (zero-padded).
- Body text under **60 words per card**. If longer, split into two cards.
- Use `<strong>` for filenames, menu commands, key actions.
- Use `<br />` only inside a single card's body when listing sub-bullets; never use `<br />` to space cards.
- Last card sets `margin-bottom:0` so the scroll box ends clean.
- Always include the `&#8595; Scroll inside the box...` hint above the scroll container so students know more content is below the fold.
- Always include the bottom-fade gradient in the scroll container background so users have a visual cue that content continues even when the OS scrollbar is hidden.
- The `silva-scroll` class hooks the styled scrollbar CSS in `silva-module.css` (visible on creativesilva.com; gracefully degrades in Canvas where custom scrollbars are stripped).

### F. What to Submit Card
```html
<div style="background:linear-gradient(180deg,rgba(255,107,26,0.22) 0%,rgba(255,107,26,0.08) 100%);border:1px solid rgba(255,107,26,0.3);border-left:6px solid #FF6B1A;border-radius:24px;padding:30px;">
  <div style="margin-bottom:8px;"><span style="font-size:14pt;color:#ffb27c;"><strong>What to Submit</strong></span></div>
  <div style="margin-bottom:14px;"><span style="font-size:18pt;color:#ffffff;"><strong>{SUBMISSION_HEADLINE}</strong></span></div>
  <div style="font-size:14pt;line-height:1.7;color:rgba(255,255,255,0.88);">{SUBMISSION_DETAILS}</div>
</div>
```

---

## 6. Asset Hosting Rules

All non-text assets must live in the repo `assets/` folder and be committed.

**Naming:**
- Lowercase preferred but not required.
- No "copy" in filenames.
- Spaces are OK but must be URL-encoded as `%20` in src/href.
- Use descriptive names: `Jimenez_Mockups.ai` not `template.ai`.
- Version swapped assets (`-v2`, `-v3`) to bust the CDN cache; repoint every reference.

**Image URLs always host from `www.creativesilva.com`** (the ONLY district-whitelisted domain; `raw.githubusercontent.com` and `cdn.jsdelivr.net` render as BROKEN images in the student Canvas iOS app, see hard rule #5). They look like:
```
https://www.creativesilva.com/assets/{PATH}
```

**PVHS logo (always use this exact URL):**
```
https://www.creativesilva.com/assets/PV%20LOGO%20NEW.png
```

**`assets/_incoming/` is a MOVE-through drop zone, not storage.** Chris drops raw images there for you to process; the folder is a staging area and must not balloon with used files.

**Workflow when user provides a new image (drops it in `assets/_incoming/`):**
1. View it, then optimize/resize for web (`sips`; heroes ~1600-1920px, floats ~1000-1200px, keep well under ~1MB).
2. Rename to convention (versioned to bust cache) and place under `assets/images/<course>/<module>/`.
3. Wire it into the page via its `https://www.creativesilva.com/assets/...` URL, commit with the HTML, push.
4. Confirm live on the public URL.
5. THEN delete the raw original(s) out of `assets/_incoming/`, including superseded versions (remove the replaced v1 AND the v2 raw once v2 is placed and live). The optimized asset is the only retained copy.

---

## 7. Bilingual Pattern

When Q5 = bilingual:
- English block has `id="top"` (which is also the Canvas-copy root).
- Spanish block has `id="espanol"` and lives **inside** the same `#top` div, separated by `border-top:2px solid rgba(255,255,255,0.10)`.
- Anchor toggles: EN header links `#espanol`, ES header links `#top`. Both update label text accordingly (`Clic para Español` vs `Back to English`).
- Spanish translations must be done with proper Spanish typography: use `&aacute;` `&eacute;` `&iacute;` `&oacute;` `&uacute;` `&ntilde;` `&iexcl;` `&iquest;`.
- Translate all section labels, titles, and body copy. Do not leave English text in the Spanish section.

---

## 8. Pre-Delivery Checklist (Run Before Committing)

Mental pass through the page. Every box must be true.

- [ ] Page title in `<head>` matches assignment.
- [ ] `--course-accent` in `:root` matches the chosen accent color.
- [ ] PVHS logo loads from `https://www.creativesilva.com/assets/PV%20LOGO%20NEW.png`.
- [ ] Hero overview image uses 52% width, no max-width cap, has shadow.
- [ ] Parent of every float-right image has `overflow:hidden`.
- [ ] Breadcrumb in title card matches the page's project context.
- [ ] No em dashes anywhere (search the file for `—` and `&mdash;`).
- [ ] All asset URLs host from `https://www.creativesilva.com/assets/...` (NEVER raw.githubusercontent.com or jsDelivr: they break in the student Canvas iOS app).
- [ ] **Deliverables callout on each submitting step, placed LOW on that step, NEVER on the overview** (each step = its own graded submission with its own deliverable, unless Chris says otherwise). See hard rule #11.
- [ ] Smart quotes used in long-form copy.
- [ ] **Overview card contains exactly 6 vocabulary cards** in the responsive grid.
- [ ] **Vocabulary definitions read at 5th grade level** (under 15 words, plain language, no jargon).
- [ ] **All body copy and step instructions read at 5th grade level** (run the §12 sniff test).
- [ ] **Cards under 60 words.** If longer, split.
- [ ] Step section wrapped in scroll container with `&#8595; Scroll inside...` hint above AND bottom-fade gradient.
- [ ] Scroll container has `class="silva-scroll"` for styled scrollbar hook.
- [ ] Horizontal scroll rows (if used) have `&#8592; Swipe or scroll &#8594;` hint below.
- [ ] Last step card uses `margin-bottom:0`.
- [ ] `silvaCopyHTML()` and `silvaDownloadHTML()` script block present.
- [ ] `<script src="/js/silva-nav.js"></script>` present.
- [ ] Download filename in `silvaDownloadHTML()` matches page slug (e.g., `{slug}-canvas.html`).
- [ ] If bilingual: ES block exists, anchor toggles work both directions, **Spanish copy at 5th grade level** (use tú, simple verbs, no formal usted register), no English text leaked into ES.
- [ ] Entry added to `curriculum.html` for each course in Q2.

---

## 9. Git Workflow

```bash
cd /Users/riva/RIVA_CODE/creativesilva-site

# Stage the new page + any new assets + updated curriculum.html
git add curriculum/shared/{slug}.html \
        assets/{any-new-assets} \
        curriculum.html

# Commit with a clean message (no em dashes)
git commit -m "$(cat <<'EOF'
Add {Assignment Title} for {Project Name}

Bilingual Canvas page with {N} step cards, scroll-boxed instructions,
{HERO_IMAGE} hero, and {TEMPLATE_FILE} download. Linked from
curriculum.html for {COURSES}.

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>
EOF
)"

git push origin main
```

GitHub Pages deploy takes about 60 seconds. The page will be live at:
```
https://www.creativesilva.com/curriculum/shared/{slug}.html
```

---

## 10. Adding the Page to curriculum.html

For each course selected in Q2, add an entry to the appropriate course array in `curriculum.html`:

```javascript
{ course: "{course-slug}",
  name: "{Step NN}: {Short Title}",
  pages: 1,
  status: "published",
  url: "curriculum/shared/{slug}.html"
},
```

Course slugs in use: `da1b`, `da2b`, `photo1`, `photo2`, `yearbook`.

### 10.1 Module numbering: Overview = Step 01 (LOCKED 2026-11-03)

Every module's **Overview is Step 01**, and work steps are **Step 02, 03, 04...** (there is no bare "Overview" that sits outside the step count, and no "Step 0"). This holds in three places, which must agree:
- **Page banner eyebrow:** `Module NN &bull; Step 01` on the Overview, `Step 02/03/04` on work steps (ES `Paso`). Builders emit this; mirror `tools/build-aperture-portrait.py`.
- **Global pager** (silva-nav `buildPager`): reads the banner eyebrow and shows `1, 2, 3, 4`. Self-adapts per module; MRC/legacy (no `Step` in the eyebrow) stay 0-based automatically. Do not renumber the invisible legacy `.silva-nav-inner` dots/breadcrumb (silva-nav strips them).
- **Catalog row labels** (`curriculum.html` `pageLabel`): numbers by POSITION so the rows read `Step 01 &middot; Overview, Step 02 &middot; <name>...`. Filenames keep the old `overview` / `step01-...` names (renaming them would break pasted Canvas links + the image catalog); the label is derived, not the filename.

### 10.1b Canvas title format (LOCKED 2026-12-02)

When a module is published to Canvas, every title carries the module name, so a missing-assignment report always shows which module a step belongs to.
- **Assignments:** `Step 0N: Module Name, Task` (example: `Step 03: Mystery Item, Cull & Edit`).
- **Overview page:** `Step 01: Module Name, Overview`.
- **Short task words (TITLES ONLY):** say `Contact`, never `Contact Sheet` (example: `Capture & Contact`). Write `Storyboard` and `Mood Board`. Page copy, step content, and the curriculum catalog keep "contact sheet" as written.
- One comma between module name and task. Single spaces. No trailing spaces.
- **Exceptions:** ungraded extra credit (Print Lab, Día de los Muertos) keeps its own name. Pre-November modules that start at Step 01 without an overview keep their numbers; their overview page is `Module Name, Overview` with no step number.

### 10.2 "Module Documents" accordion + capture lists (LOCKED 2026-11-03)

A module's downloadable documents appear in the catalog in a gold **Module Documents** sub-accordion after the last step (teacher convenience: grab/reprint without opening the page). It is generated:
- Store each doc in `assets/course-documents/` named `<Module-Prefix>-<Type>-EN/ES.<ext>`: `-Reflection-`, `-Photo2-Reflection-` (photo2 variant), `-Capture-List-`, `-Project-Folder-Photo1/2.zip`, `-Worksheet-`, `-Guide.pdf`. The prefix matches the module's overview-filename slug (TitleCase-hyphenated); add an alias in `tools/build-module-docs.py` if the slug differs from the doc prefix (e.g. `ocf` -> `Off-Camera-Flash`).
- Run `python3 tools/build-module-docs.py --write`; it rebuilds the `MODULE_DOCS` map in `curriculum.html`. Slides/syllabi/lab agreements are excluded.
- **Capture lists** (photo walks) are **separate EN + ES** (never bilingual), a printable **half-sheet 2-up** handout titled "Hunt for These Six" / "Busca Estas Seis" (the six B&W + composition concepts from the module vocab, with a check box each). Name them `<Module-Prefix>-Capture-List-EN.docx` / `-ES.docx`. Backfill the same format for every photo walk.

### 10.3 Publishing a Module to Teachers (Public Share, LOCKED 2026-11-15)

Any module can be given an **independent public link** to hand to another teacher: a self-contained copy that carries its OWN Copy URL / Copy HTML / Download All tools and has **zero links back to the curriculum catalog** or teacher tools. Do this **ONLY when Chris asks** ("publish module X" / "make it public" / "share it with a teacher"). Canonical build: `tools/build-cereal-box.py`; live example **www.creativesilva.com/share/cereal-box/**. See [[silva-framework-shared-module]], [[cereal-box-module]].

**Two-pass builder.** The module builder runs twice via a `MODE` global and writes two coherent copies from the SAME step functions, so the student-facing content stays identical on both surfaces:
- `MODE="cur"` &rarr; `curriculum/shared/<slug>-*.html`: the in-catalog module (site nav + catalog breadcrumb via `silva-nav.js`).
- `MODE="std"` &rarr; `share/<slug>/` (`index.html` + `step0N-*.html`): the public copy, wrapped by a local `wrap_standalone` (module CSS only, **NO `silva-nav.js`**, no site nav / Equipment Manager / Catalog, no catalog breadcrumb, internal step links only, language toggle kept). Assets load absolute from `www.creativesilva.com` so it works from the `/share/` path. The `#top` content block is **byte-identical** between the two copies: when asked for parity, verify by diffing `#top` of the `cur` vs `std` page.

**Catalog-free teacher toolbar (std pass only).** `wrap_standalone` renders a `.silva-share-bar` **UNDER** the nav row (its own full-width strip; do NOT put it inside the nav's `nowrap` flex row, which squeezes it and misaligns it). It shows a **Teacher tools** label + three teal pills, wired by an inline script:
- **Copy URL** = `location.href`.
- **Copy HTML** = the `#top` outerHTML (the same Canvas-pasteable block the catalog's Copy HTML copies).
- **Download All** = fetches every page's `#top` and bundles them into one `<slug>-all-pages.md` (each page in a fenced `html` block). The page list (`FILES_STD`) + module name (`SHARE_NAME`) are embedded so it bundles exactly that module's pages.

**To make another module shareable:** port the two-pass pattern into its builder (the `MODE` global, `FILES_STD`, `SHARE_NAME`, and the `wrap_standalone` + `.silva-share-bar` toolbar + inline script), then build both passes. Crib verbatim from `build-cereal-box.py`. Nothing on the public copy may link back to the catalog or site nav.

**Internal hub: the catalog "Shared Modules" section.** When Chris publishes a module, add one entry to the `SHARED_MODULES` array in `curriculum.html`:

```javascript
{ name: "Cereal Box Group Project", course: "Digital Arts",
  desc: "One-line description for the card.",
  url: "/share/<slug>/" }
```

`buildSharedModules()` (called in `renderCourses`, right after Teacher Resources) renders a gated **"Shared Modules &middot; Public Links"** accordion: each module is a row with its description, its independent public `/share/` link, **Copy Link**, and **Open**. Every link is independent of the others. This section is Chris's own view (behind the catalog gate); the `/share/` links themselves are public, no gate.

---

## 11. Reference Files

When in doubt, copy the structure from these proven builds:

| File | What it demonstrates |
|------|---------------------|
| `curriculum/shared/jimenez-step05-mockups.html` | Custom Client variant, bilingual, scroll-boxed steps, hero image, template download |
| `curriculum/shared/jimenez-spring-final.html` | Earlier Jimenez build (header pattern reference) |
| `css/silva-module.css` | All `.silva-*` class definitions |
| `js/silva-nav.js` | Site nav behavior (scroll, mobile menu) |

---

## 12. Writing Voice & Reading Level (5th Grade, EN + ES)

PVHS students read at a wide range of levels. Writing every assignment at a **5th grade reading level** means every student can succeed regardless of where they're at. This is not dumbing down: it's removing friction so the design challenge stays the focus.

### English: 5th grade rules

1. **Short sentences.** Aim for 12-15 words. Hard cap at 20.
2. **Plain words.** Use the everyday word, not the fancy one.
   - "use" not "utilize"
   - "help" not "facilitate"
   - "show" not "demonstrate"
   - "start" not "commence"
   - "make" not "construct"
   - "find" not "locate" or "identify"
   - "look at" not "examine"
   - "before" not "prior to"
   - "after" not "subsequent to"
   - "about" not "regarding"
3. **Active voice always.** "Open the file" not "The file should be opened."
4. **One idea per sentence.** Split compound sentences.
5. **Lead with the action.** "Click Save." not "It is important that you remember to click Save."
6. **No filler phrases.** Cut these on sight:
   - "It is important to note that..." → just say the thing
   - "In this assignment, students will..." → "You will..."
   - "Please be sure to..." → just give the instruction
   - "As mentioned previously..." → trust the reader
7. **Use "you" and "your".** Direct address. Treat the student as a person, not a category.
8. **Define jargon inline the first time.** "Embed the image (this means copy it into the file so it cannot break)."
9. **Numbers over words for steps.** "5 items" not "five items" when it's a count.
10. **Test it:** read the sentence out loud. If you stumble, rewrite it.

### Spanish: 5th grade rules (Santa Maria / Mexican Spanish register)

1. **Use tú, not usted.** Students are peers, not strangers. "Abre el archivo" not "Abra usted el archivo."
2. **Present indicative beats subjunctive.** "Necesitas hacer esto" not "Es necesario que hagas esto."
3. **Common verbs only.** hacer, ver, poner, abrir, guardar, escoger, encontrar, usar. Skip Latinate verbs.
4. **Short sentences.** Same 12-15 word target.
5. **Avoid passive constructions** with "se". "Guarda el archivo" not "El archivo se guarda."
6. **Cognates are your friend** for technical terms students already know in English: archivo, imagen, color, copia, salvar/guardar, exportar.
7. **Common kid-friendly words for definitions:**
   - "cosa" or "elemento" not "objeto"
   - "foto" not "imagen" when casual
   - "elegir" or "escoger" not "seleccionar"
   - "hacer" not "realizar" or "crear"
   - "ver" not "visualizar" or "observar"
8. **Use accents correctly.** `&aacute;` `&eacute;` `&iacute;` `&oacute;` `&uacute;` `&ntilde;` `&iexcl;` `&iquest;`.
9. **Regional flavor:** the Santa Maria community is largely Mexican-American. Lean Mexican Spanish (avoid Castilian "vosotros", avoid Argentine "vos"). When unsure, use neutral Latin American Spanish.

### Anti-bloat sniff test

Before committing, scan every card and ask:
- Could I cut this sentence and still get the point across? → Cut it.
- Does this card go over 60 words? → Split it.
- Am I explaining why before saying what to do? → Flip the order.
- Did I use a word a 5th grader wouldn't say at recess? → Swap it.
- Did I write "In this step, you will..." as a sentence opener? → Just start with the verb.

### Vocabulary words: how to pick the 6

The Overview's 6 vocab words are not a generic glossary. Each word must be:
- A term the student will actually encounter in the step cards or submission
- A word a 5th grader might not know yet
- Either a domain term (mockup, embed, vector) or a process term (preset, artboard, proof)
- Defined in under 15 words, in language that doesn't itself need definitions

Examples (Jimenez Step 05):
- **Mockup** — A fake photo of your design on a real item, like a shirt or sign.
- **Artboard** — One page inside an Illustrator file. One file can hold many.
- **Embed** — Copy an image into the file so it cannot break or go missing.
- **Vector** — A drawing made of lines and shapes, not dots, so it stays sharp at any size.
- **Preset** — A saved setup. You pick it once and it fills in all the right options.
- **Proof** — A practice version you show the client before the final.

Spanish translations should match the same plain register:
- **Mockup** — Una foto falsa de tu diseño en algo real, como una camisa o un letrero.
- **Mesa de trabajo** — Una página dentro de un archivo de Illustrator. Un archivo puede tener muchas.

---

## 13. Scroll & Overflow Patterns

Long content needs visible scroll cues. Default browser scrollbars are often invisible on dark backgrounds, and Canvas strips most custom scrollbar CSS. **Always pair scroll with a visible affordance** (hint text, gradient fade, or arrow).

### When to use vertical vs horizontal scroll

| Content type | Pattern | Why |
|--------------|---------|-----|
| Step-by-step instructions (6+ cards) | Vertical scroll box | Students read top to bottom, expect to scroll |
| FAQ / Q&A list | Vertical scroll box | Same reading flow |
| Vocabulary (exactly 6 words) | Responsive grid, NO scroll | 6 fits cleanly without overflow |
| Tips / "Did you know" | Vertical scroll if 5+ entries | Otherwise inline |
| Example image gallery (4+) | Horizontal scroll row | Visual content scans side to side |
| Comparison cards (before/after, A/B/C) | Horizontal scroll row | Side-by-side comparison is the point |
| Reference table (wide) | Horizontal scroll | Tables can't reflow narrow without breaking |
| Video embeds | NO scroll, stack vertically | Iframes don't scroll well inside scroll boxes |

### Vertical scroll box (canonical pattern)

Used in §5.E for step instructions. Repeated here for clarity.

```html
<!-- Hint above the scroll box -->
<div style="font-size:11pt;color:#ffb27c;margin-bottom:8px;opacity:0.85;">&#8595; Scroll inside the box to see all {N} steps</div>

<!-- The scroll box itself -->
<div class="silva-scroll" style="max-height:480px;overflow-y:auto;padding:12px 14px 18px;border:1px solid rgba(255,107,26,0.18);border-radius:14px;background:linear-gradient(to bottom, rgba(0,0,0,0.18) 0%, rgba(0,0,0,0.18) 88%, rgba(255,107,26,0.18) 100%);">
  <!-- cards here -->
</div>
```

Three visible affordances stacked:
1. **Text hint above** — tells students there's more inside, gives the count
2. **Bordered container** — makes the scroll boundary obvious
3. **Bottom gradient fade** — visual "more below" cue that works without scrollbar

### Horizontal scroll row (for galleries, comparison cards)

```html
<!-- Hint below the scroll row -->
<div style="overflow-x:auto;display:flex;gap:14px;padding:6px 2px 14px;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;border:1px solid rgba(95,143,191,0.18);border-radius:14px;background:rgba(0,0,0,0.18);">
  <div style="flex:0 0 260px;scroll-snap-align:start;background:rgba(0,0,0,0.32);border:1px solid rgba(95,143,191,0.22);border-radius:12px;padding:14px 16px;margin:8px 0 8px 8px;">
    <!-- card 1 content -->
  </div>
  <div style="flex:0 0 260px;scroll-snap-align:start;background:rgba(0,0,0,0.32);border:1px solid rgba(95,143,191,0.22);border-radius:12px;padding:14px 16px;margin:8px 0;">
    <!-- card 2 content -->
  </div>
  <!-- ...add gap on last card right side: margin:8px 8px 8px 0; -->
</div>
<div style="font-size:11pt;color:#9ecbff;opacity:0.75;text-align:center;margin-top:6px;">&#8592; Swipe or scroll to see more &#8594;</div>
```

Key inline styles for horizontal scroll:
- `overflow-x:auto` — enables horizontal scroll
- `display:flex; gap:14px` — lays cards in a row
- `scroll-snap-type:x mandatory` + `scroll-snap-align:start` on cards — snaps to each card
- `-webkit-overflow-scrolling:touch` — momentum scroll on iOS
- `flex:0 0 260px` on cards — fixed width per card (don't let them shrink)

### Styled scrollbar CSS (lives in `silva-module.css`)

The `silva-scroll` class hooks these styles. Visible on creativesilva.com preview; degrades gracefully in Canvas (Canvas strips custom scrollbar styles, falls back to OS default).

```css
.silva-scroll::-webkit-scrollbar {
  width: 10px;
  height: 10px;
}
.silva-scroll::-webkit-scrollbar-track {
  background: rgba(255,255,255,0.04);
  border-radius: 5px;
}
.silva-scroll::-webkit-scrollbar-thumb {
  background: #5f8fbf;
  border-radius: 5px;
  border: 2px solid transparent;
  background-clip: padding-box;
}
.silva-scroll::-webkit-scrollbar-thumb:hover {
  background: #9ecbff;
  background-clip: padding-box;
  border: 2px solid transparent;
}
/* Firefox */
.silva-scroll {
  scrollbar-width: thin;
  scrollbar-color: #5f8fbf rgba(255,255,255,0.04);
}
```

If `silva-module.css` does not yet contain these rules, add them as part of the build.

### Rule of thumb on scroll height

- Vertical scroll: `max-height:480px` keeps about 3 cards visible at a time on desktop. Don't go over 540px (loses the "scroll me" feel).
- Horizontal scroll: don't fix height. Let cards size naturally. Cap visible width with the container.

---

## 14. Migrating Legacy Canvas Code to This Framework

When the user pastes outdated Canvas HTML and asks to upgrade it, follow this exact sequence. Do NOT try to surgically edit the old HTML. Build a fresh page using the framework and port the content in.

### Step 1: Parse the old code

Read the pasted code and extract:
- Project / client name
- Step number (if part of a series)
- Step / assignment title
- Overview paragraphs (often labeled "Description", "Introduction", or "Overview")
- Step-by-step instructions (often a `<ol>` or a series of `<h3>` blocks)
- Image references (note all `<img src="...">` URLs)
- Download links (any `<a href>` pointing to .ai, .psd, .pdf, .zip files)
- Submission requirements (often labeled "Deliverables", "Submit", "What to Turn In")
- Bilingual content (is there a `lang="es"` section, a "Español" anchor, or two separate language blocks?)

### Step 2: Run the intake questions from §1

Confirm with the user even if the old code answers most. Specifically ALWAYS ask:
- **Style variant** (Stock or Custom) — legacy code is often plain HTML with no theme; user choice matters here
- **6 vocabulary words** — almost no legacy page has these; you must collect them
- **Reading level confirmation** — legacy code is usually written for teachers, not students; confirm permission to rewrite at 5th grade level
- **Hero image** — old code may reference broken or Canvas-hosted images; confirm what to use

### Step 3: Extract and rewrite content

Pull copy from the old HTML and rewrite each chunk per §12. Do not paste old paragraphs verbatim. Mapping:

| Legacy section | New section |
|---------------|------------|
| Title / heading | §5.A Title Card |
| Overview / Description / Introduction | §5.B Overview Card body |
| (NEW — gather from user) | §5.B Vocabulary grid (6 words) |
| Downloads / Resources / Template | §5.C Project File Download |
| Tips / Notes / Hints | §5.D Tips Card |
| Instructions / Steps / Procedure | §5.E Step cards (renumber as 01., 02., 03.) |
| Deliverables / Submission / Turn In | §5.F What to Submit |

### Step 4: Migrate assets

For every image and downloadable file in the old HTML:
- If hosted at `canvas.instructure.com/files/...` or any Canvas URL, ask the user to provide the original file and add it to `/assets/`.
- If hosted at a third-party URL (Imgur, Dropbox, Google Drive), ask the user if it should be moved to `/assets/`. Default: yes.
- If already at `raw.githubusercontent.com/creativesilva/creativesilva-site/...`, keep as is.
- Rename any file containing "copy" in its name.

### Step 5: Build the new page

Create a fresh file at `curriculum/shared/{slug}.html`. Use the §4 outer scaffold. Drop the rewritten content into the §5 section templates. Do NOT try to preserve old inline styles, classes, or structure.

### Step 6: Add what was missing

Legacy pages are almost always missing all of these. Add them all:
- Title card with PV logo, breadcrumb, language toggle
- Vocabulary grid (6 cards) inside the Overview
- Scroll affordance ("Scroll inside..." hint + bottom gradient) on long instruction sections
- Spanish translation if bilingual was requested
- Copy/Download Canvas HTML buttons
- raw.githubusercontent URLs replacing all relative or Canvas-hosted image paths
- `silvaCopyHTML()` / `silvaDownloadHTML()` script block at the bottom
- `<script src="/js/silva-nav.js">` tag

### Step 7: Run the §8 Pre-Delivery Checklist

Every item must pass before commit.

### Step 8: Commit and push per §9

Use a commit message like: `Migrate {Project} {Step} from legacy Canvas HTML to framework`.

### Legacy code red flags to look for

When you see any of these in the pasted old HTML, treat it as a signal that a rewrite (not a patch) is the right move:

- `<table>` used for layout (instead of content tabular data)
- Inline `<font face="...">` or mixed font families
- Hard-coded pixel widths (`width="600"`) that won't reflow
- `<center>` or `<marquee>` tags (yes, they still show up)
- Em dashes everywhere (`—`, `&mdash;`)
- Canvas-hosted image URLs (`canvas.instructure.com/files/...`)
- Long unbroken paragraphs (over 80 words)
- Teacher-voice copy like "Students will be expected to demonstrate..."
- Passive voice throughout
- No vocabulary section
- No language toggle (even if school has bilingual students)
- Inline `style="font-family:Times..."` or other non-Arial fonts
- Buttons that link to "javascript:void(0)" or other dead handlers
- Images sized in absolute pixels with no `max-width` or `min-width`

### What NOT to do

- **Don't preserve the old layout** out of "respect" for the original. The whole point of the migration is to standardize.
- **Don't keep teacher-voice copy.** Rewrite it to student-voice at 5th grade level.
- **Don't try to make one giant Edit** to convert old HTML to new. Build fresh; port content in.
- **Don't skip the vocabulary cards** because the old code didn't have them. They are required.
- **Don't migrate without asking the user for the 6 vocab words.** You can suggest a starter set drawn from the content, but the teacher gets final say.

---

## 15. Common Mistakes to Avoid

1. **Capping the hero image with `max-width`.** Don't. It needs to scale.
2. **Forgetting `overflow:hidden` on a parent that contains a float-right image.** The next section will break layout.
3. **Putting `Step XX` twice** (once in the breadcrumb, once in the title). Pick one.
4. **Two-row headers.** Compact single-row only. Logo | breadcrumb+title centered | language toggle.
5. **Using em dashes.** Hard ban. Use colons or commas. Search `—` and `&mdash;` before commit.
6. **Forgetting the script block.** Without `silvaCopyHTML()` defined, the copy button silently fails.
7. **Linking to `/curriculum/digarts1/something.ai` instead of `/assets/something.ai`.** Canvas-pasted HTML can't resolve relative paths from a different course.
8. **Leaving "copy" in a filename** (e.g., `Jimenez_Mockups copy.ai`). Rename before committing.
9. **Skipping the Spanish translation** and just pasting English in the ES block. Either translate it properly or set Q5 = English-only.
10. **Bloated step cards.** If a card needs more than ~80 words, split it. Students will skim.

---

## 16. AI Image Disclaimer Footer (Required on Any Page Using AI Imagery)

Every page that uses AI-generated imagery must include a small disclaimer footer at the bottom of each language section. This addresses:

- Transparency about AI use (parents, students, admin)
- Known biases in AI image generators (body proportions, features, stereotypes)
- Distinguishing AI hero/staged photos from real student work on the same page
- Honest invitation for feedback

### When to include
- ✅ Any page with AI-generated photos of people (hero images, journal photos, staged scenes)
- ✅ Any page with AI-generated branding mockups, product staging, or composite imagery
- ❌ Pages that ONLY use real photos (e.g., About Mr. Silva using his actual headshot)
- ❌ Pages with no imagery at all

### Where to place
- Inside the EN language section: AFTER the last content card (typically "What to Submit" or "Begin Now"), BEFORE the closing `</div><!-- /English padding -->`
- Inside the ES language section: same position, mirrored
- Never in the title header card. Never above the fold.

### Wording (do NOT alter unless the teacher explicitly approves changes)

**English:**
```
The images on this page are AI-generated and do not show real students. AI tools can produce exaggerated body proportions, features, or other distortions that sometimes reflect biases built into the technology. All images are made to be school-appropriate. I keep working to improve the process. Questions and feedback welcome.
```

**Spanish:**
```
Las imágenes en esta página son generadas con IA y no muestran a estudiantes reales. Las herramientas de IA pueden producir proporciones del cuerpo exageradas, rasgos u otras distorsiones que a veces reflejan los sesgos de esta tecnología. Todas las imágenes son creadas para ser apropiadas para la escuela. Sigo trabajando para mejorar el proceso. Preguntas y comentarios son bienvenidos.
```

### HTML template (dark mode, swap accent color per page palette)

```html
<!-- AI Image Disclaimer -->
<div style="margin-top:24px;padding-top:16px;border-top:1px solid rgba(255,255,255,0.10);">
  <div style="font-size:10pt;color:rgba(255,255,255,0.50);line-height:1.55;font-style:italic;">
    <span style="color:{ACCENT_LIGHT};font-style:normal;font-weight:bold;">&#9432;</span> The images on this page are AI-generated and do not show real students. AI tools can produce exaggerated body proportions, features, or other distortions that sometimes reflect biases built into the technology. All images are made to be school-appropriate. I keep working to improve the process. Questions and feedback welcome.
  </div>
</div>
```

For Spanish, swap the comment to `<!-- Aviso sobre Imágenes IA -->` and use the Spanish copy with proper HTML entities for accents.

### Accent color (the ⓘ icon)

| Page palette | `{ACCENT_LIGHT}` value |
|--------------|-----------------------|
| Photo 1B / Revisit (dark teal) | `#80e0e0` |
| Jimenez / Custom Client (dark blue) | `#9ecbff` |
| Sauce Baby (dark purple) | `#d9b3ff` |
| PVHS Stock (light teal page) | `#007474` (use solid teal, not light) |

### Styling rules

- **Tiny**: 10pt font size (smaller than body, larger than copyright fine print)
- **Subtle**: muted text color (50% opacity white on dark / 50% black on light)
- **Italic** body text to visually separate from main content
- **Bold non-italic icon** in the page's light-accent color for a small visual cue
- **Border-top divider** above to mark the boundary
- **Tucked**: never inside another card; sits as its own block at the very bottom

### Pre-commit check
Search the page for `AI Image Disclaimer` (EN comment) and `Aviso sobre Im&aacute;genes IA` (ES comment). Both must be present on AI-imagery pages. If either is missing, add it before commit.

---

**End of framework. If anything in a build doesn't match this doc, fix the build, not the doc.**
