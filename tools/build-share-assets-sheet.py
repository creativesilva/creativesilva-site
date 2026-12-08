#!/usr/bin/env python3
"""Build the student print handout: Share Your Assets (Creative Cloud Libraries).

A 2-sided LETTER sheet for printing and laminating. English on the front,
Spanish on the back. LIGHT variant of the Silva Angular Framework: same zero
radius, same PVHS teal, same eyebrow / hairline / numbered-badge system, but on
white so a school copier prints it cleanly and lamination does not glare.

Steps verified 2026-12-02 against Chris's own Illustrator 2027 Libraries panel
plus Adobe's current help pages (updated Oct 22, 2026):
  helpx.adobe.com/illustrator/desktop/get-started/learn-the-basics/
    create-and-manage-creative-cloud-libraries.html
    creative-cloud-libraries.html
    share-and-collaborate-on-creative-cloud-libraries.html

Illustrator's UI is English, so the Spanish side keeps the English button names
in bold and explains them in Spanish. That is what students actually see.

Usage:  python3 tools/build-share-assets-sheet.py
Output: assets/course-documents/Share-Your-Assets-Illustrator.pdf
"""

import base64
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from silva_framework import ban_check  # shared guard: em dashes + banned words

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "assets", "course-documents")
LOGO = os.path.join(ROOT, "assets", "PV_Square_Logo.png")
CHROME = next((c for c in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome") if os.path.exists(c)), "google-chrome")

# The public standalone page (teachers outside PVHS open this link).
SHARE_DIR = os.path.join(ROOT, "share", "share-your-assets")
PREVIEW_DIR = os.path.join(ROOT, "assets", "images", "share", "share-your-assets")
HOST = "https://www.creativesilva.com"

# ── Variants ──────────────────────────────────────────────────────────────────
# Same sheet, different credit line. Each teacher gets their own name on it so it
# reads as THEIR handout, not a copy of someone else's.
VARIANTS = [
    {
        "key": "silva",
        "pdf": "Share-Your-Assets-Illustrator.pdf",
        "footer": "Pioneer Valley High School &middot; Mr. Silva &middot; www.creativesilva.com",
    },
    {
        "key": "mankin",
        "pdf": "Share-Your-Assets-Illustrator-Mankin.pdf",
        "footer": "Pioneer Valley High School &middot; Ms. Mankin &middot; Digital Arts 1 &amp; 2",
    },
]
SHARED_VARIANT = "mankin"  # the one the public share page features

# ── Light print palette ───────────────────────────────────────────────────────
# Print-weight versions of the framework accents. #00b8b8 is a screen teal and
# washes out on paper, so the sheet uses the PVHS solid #007474 throughout.
TEAL = "#007474"
TEAL_DEEP = "#00494a"
TEAL_TINT = "#eef6f6"
ORANGE = "#c0450a"
ORANGE_TINT = "#fdf2eb"
INK = "#1a1a1a"
MUTE = "#5a5a5a"
RULE = "#d7d7d7"


def b64(path):
    with open(path, "rb") as fh:
        return base64.b64encode(fh.read()).decode("ascii")


# ── Content ───────────────────────────────────────────────────────────────────
EN = {
    "lang": "en",
    "eyebrow": "Quick Guide",
    "title": "Share Your Assets",
    "sub": "Creative Cloud Libraries in Adobe Illustrator",
    "lead": "A library is a box that holds your logo, your colors, and your font styles. "
            "Share the box with a partner and you both design with the same ones.",
    "chip": "Illustrator 2027",
    "note": "",
    "groups": [
        ("Make Your Library", [
            "Go to <b>Window &gt; Libraries</b>. The Libraries panel opens on the right side.",
            "Click <b>+ Create new library</b>. Type a name, like your project name. Click <b>Create</b>.",
        ]),
        ("Put Your Assets In It", [
            "Drag your logo from the artboard into the panel. That saves the art.",
            "Click a shape. Then click the <b>+</b> button at the bottom of the panel and pick the fill color. "
            "That saves the hex code.",
            "Click your text. Then click <b>+</b> and pick the character style. That saves the font, the size, "
            "and the spacing.",
        ]),
        ("Share It With A Partner", [
            "Click the lines icon at the top right of the panel. Choose <b>Invite people</b>.",
            "Type your partner&#x2019;s school email. It is their 6 digit student number, like this:"
            "<br /><span class='mono'>123456@students-smjuhsd.org</span>",
            "Pick <b>Can Edit</b> so they can change things, or <b>Can view &amp; use</b> so they can only use them. "
            "Then click the blue invite button.",
        ]),
        ("Your Partner Opens It", [
            "Your partner gets an email invite and clicks the link. Or they open the <b>Creative Cloud</b> "
            "app and click the bell.",
            "They click <b>Accept</b>. To use an asset, hold <b>Option</b> and drag it onto the artboard. "
            "That makes their own copy to edit. This is the best way.",
        ]),
    ],
    "remember_label": "Remember",
    "remember": [
        ("Option makes it yours.", "Your copy stays the same. With no Option, it stays linked: when the owner changes it, yours changes too."),
        ("Fonts have to match.", "An Adobe font will work for your partner. A font you installed yourself will not."),
        ("Only the owner can delete it.", "If you delete the library, it is gone for everyone in it."),
    ],
    "footer": "Pioneer Valley High School &middot; Mr. Silva &middot; www.creativesilva.com",
    "flip": "Espa&ntilde;ol on the back &#x2192;",
}

ES = {
    "lang": "es",
    "eyebrow": "Gu&iacute;a R&aacute;pida",
    "title": "Comparte Tus Recursos",
    "sub": "Bibliotecas de Creative Cloud en Adobe Illustrator",
    "lead": "Una biblioteca es una caja que guarda tu logotipo, tus colores y tus estilos de letra. "
            "Comparte la caja con un compa&ntilde;ero y los dos dise&ntilde;an con los mismos.",
    "chip": "Illustrator 2027",
    "note": "Illustrator est&aacute; en ingl&eacute;s. Los botones en <b>negrita</b> son los que ver&aacute;s en la pantalla.",
    "groups": [
        ("Crea Tu Biblioteca", [
            "Ve a <b>Window &gt; Libraries</b>. El panel Libraries se abre del lado derecho.",
            "Haz clic en <b>+ Create new library</b>. Escribe un nombre, como el nombre de tu proyecto. "
            "Haz clic en <b>Create</b>.",
        ]),
        ("Guarda Tus Recursos", [
            "Arrastra tu logotipo de la mesa de trabajo al panel. As&iacute; se guarda el arte.",
            "Haz clic en una forma. Luego haz clic en el bot&oacute;n <b>+</b> de abajo del panel y elige el color de "
            "relleno. As&iacute; se guarda el c&oacute;digo hex.",
            "Haz clic en tu texto. Luego haz clic en <b>+</b> y elige el estilo de car&aacute;cter. As&iacute; se guarda "
            "la fuente, el tama&ntilde;o y el espacio.",
        ]),
        ("Comparte Tu Biblioteca", [
            "Haz clic en el icono de l&iacute;neas de arriba a la derecha del panel. Elige <b>Invite people</b>.",
            "Escribe el correo escolar de tu compa&ntilde;ero. Es su n&uacute;mero de estudiante de 6 d&iacute;gitos, "
            "as&iacute;:<br /><span class='mono'>123456@students-smjuhsd.org</span>",
            "Elige <b>Can Edit</b> para que pueda cambiar cosas, o <b>Can view &amp; use</b> para que solo las use. "
            "Luego haz clic en el bot&oacute;n azul de invitaci&oacute;n.",
        ]),
        ("Tu Compa&ntilde;ero La Abre", [
            "Tu compa&ntilde;ero recibe una invitaci&oacute;n por correo y hace clic en el enlace. O abre la app "
            "<b>Creative Cloud</b> y hace clic en la campana.",
            "Hace clic en <b>Accept</b>. Para usar un recurso, mantiene <b>Option</b> y lo arrastra a la mesa "
            "de trabajo. As&iacute; tiene su propia copia para editar. Es la mejor forma.",
        ]),
    ],
    "remember_label": "Recuerda",
    "remember": [
        ("Option la hace tuya.", "Tu copia no cambia. Sin Option, queda enlazada: si el due&ntilde;o la cambia, la tuya cambia tambi&eacute;n."),
        ("Las fuentes deben coincidir.", "Una fuente de Adobe s&iacute; funciona para tu compa&ntilde;ero. "
                                         "Una fuente que t&uacute; instalaste no funciona."),
        ("Solo el due&ntilde;o puede borrarla.", "Si borras la biblioteca, se borra para todos."),
    ],
    "footer": "Pioneer Valley High School &middot; Mr. Silva &middot; www.creativesilva.com",
    "flip": "&#x2190; English on the other side",
}


def render_page(d, logo_b64):
    """One side of the sheet. Steps number continuously across all four groups."""
    n = 0
    cards = []
    for gi, (heading, steps) in enumerate(d["groups"]):
        rows = []
        for s in steps:
            n += 1
            rows.append(
                f'<div class="step"><div class="badge">{n}</div><div class="steptext">{s}</div></div>'
            )
        cards.append(
            f'<section class="card">'
            f'<div class="chiprow"><span class="gnum">{gi + 1}</span>'
            f'<h2 class="gtitle">{heading}</h2></div>'
            f'<div class="hair"></div>'
            f'{"".join(rows)}</section>'
        )

    # Two balanced columns: groups 1 and 2 left, 3 and 4 right. Equal-width grid
    # tracks keep every card edge in one straight vertical line down the page.
    left = cards[0] + cards[1]
    right = cards[2] + cards[3]

    rem = "".join(
        f'<li><b>{lead}</b> {body}</li>' for lead, body in d["remember"]
    )
    note = f'<p class="uinote">{d["note"]}</p>' if d["note"] else ""

    # Spanish runs about 15% longer than English for the same meaning, and it also
    # carries the extra "buttons are in English" note. Without its own type scale it
    # pushes the Remember bar onto a third page. One notch down keeps each language
    # on exactly one side and is invisible across a page flip.
    scale = "1" if d["lang"] == "en" else "0.9"

    return f"""
<div class="sheet" style="--s:{scale};">
  <header class="head">
    <img class="logo" src="data:image/png;base64,{logo_b64}" alt="Pioneer Valley High School" />
    <div class="headtext">
      <p class="eyebrow">{d["eyebrow"]}</p>
      <h1 class="title">{d["title"]}</h1>
      <div class="titlerule"></div>
      <p class="sub">{d["sub"]}</p>
    </div>
    <span class="appchip">{d["chip"]}</span>
  </header>

  <p class="lead">{d["lead"]}</p>
  {note}

  <div class="cols">
    <div class="col">{left}</div>
    <div class="col">{right}</div>
  </div>

  <section class="remember">
    <div class="remlabel">{d["remember_label"]}</div>
    <ul>{rem}</ul>
  </section>

  <footer class="foot">
    <span>{d["footer"]}</span>
    <span class="flip">{d["flip"]}</span>
  </footer>
</div>
"""


def build_html(footer):
    logo_b64 = b64(LOGO)
    css = f"""
    @page {{ size: letter portrait; margin: 0; }}
    * {{ box-sizing: border-box; }}
    html, body {{ margin: 0; padding: 0; background: #fff; }}
    body {{
      font-family: Arial, Helvetica, sans-serif;
      color: {INK};
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    /* 0.42in safe margin all round: enough that a laminator trim never eats copy. */
    .sheet {{
      width: 8.5in; height: 11in;
      padding: 0.42in 0.46in 0.34in;
      display: flex; flex-direction: column;
      page-break-after: always;
    }}
    .sheet:last-child {{ page-break-after: auto; }}

    /* ── Header ── */
    .head {{
      display: flex; align-items: center; gap: 14px;
      border-bottom: 3px solid {TEAL};
      padding-bottom: 10px; margin-bottom: 12px;
    }}
    .logo {{ width: 52px; height: 52px; flex: 0 0 auto; }}
    .headtext {{ flex: 1 1 auto; min-width: 0; }}
    .eyebrow {{
      margin: 0 0 3px; font-size: 7.5pt; font-weight: bold;
      letter-spacing: 0.22em; text-transform: uppercase; color: {TEAL};
    }}
    .title {{ margin: 0; font-size: 29pt; line-height: 1.05; color: {TEAL_DEEP}; letter-spacing: -0.01em; }}
    .titlerule {{ width: 60px; height: 3px; background: {TEAL}; margin: 7px 0 6px; }}
    .sub {{ margin: 0; font-size: 11pt; color: {MUTE}; }}
    .appchip {{
      flex: 0 0 auto; align-self: flex-start;
      font-size: 7.5pt; font-weight: bold; letter-spacing: 0.14em; text-transform: uppercase;
      color: #fff; background: {TEAL}; padding: 5px 10px;
    }}

    .lead {{ margin: 0 0 calc(14px * var(--s)); font-size: calc(12.5pt * var(--s)); line-height: 1.45; }}
    .uinote {{
      margin: 0 0 calc(14px * var(--s)); font-size: calc(10.5pt * var(--s));
      line-height: 1.42; color: {TEAL_DEEP};
      background: {TEAL_TINT}; border-left: 5px solid {TEAL}; padding: 10px 14px;
    }}

    /* ── Two equal columns, cards aligned in straight vertical tracks ── */
    .cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0 20px; flex: 1 1 auto; align-content: start; }}
    .col {{ min-width: 0; }}
    .card {{
      background: {TEAL_TINT};
      border: 1px solid #cfe1e1;
      border-left: 6px solid {TEAL};
      padding: calc(18px * var(--s)) 20px calc(16px * var(--s));
      margin-bottom: calc(18px * var(--s));
    }}
    .chiprow {{ display: flex; align-items: center; gap: 11px; }}
    .gnum {{
      flex: 0 0 auto; width: 26px; height: 26px;
      background: {TEAL}; color: #fff;
      font-size: 12pt; font-weight: bold;
      display: flex; align-items: center; justify-content: center;
    }}
    .gtitle {{
      margin: 0; font-size: calc(14pt * var(--s)); line-height: 1.15; color: {TEAL_DEEP};
      letter-spacing: 0.01em; text-transform: uppercase;
    }}
    .hair {{ width: 54px; height: 3px; background: {TEAL}; margin: calc(10px * var(--s)) 0 calc(14px * var(--s)); }}

    .step {{ display: flex; align-items: flex-start; gap: 11px; margin-bottom: calc(15px * var(--s)); }}
    .step:last-child {{ margin-bottom: 2px; }}
    /* Fixed-width badge column so every line of step text starts on the same x. */
    .badge {{
      flex: 0 0 24px; width: 24px; height: 24px;
      border: 2px solid {TEAL}; color: {TEAL_DEEP}; background: #fff;
      font-size: 11pt; font-weight: bold;
      display: flex; align-items: center; justify-content: center;
      font-variant-numeric: tabular-nums;
    }}
    .steptext {{ flex: 1 1 auto; min-width: 0; font-size: calc(12pt * var(--s)); line-height: 1.45; }}
    .steptext b {{ color: {TEAL_DEEP}; }}
    .mono {{
      display: inline-block; margin-top: 5px;
      font-family: "Courier New", Courier, monospace;
      font-size: 10.5pt; background: #fff; border: 1px solid #cfe1e1;
      padding: 3px 7px; white-space: nowrap;
    }}

    /* ── Remember bar ── */
    .remember {{
      background: {ORANGE_TINT};
      border: 1px solid #f0d4c2; border-left: 6px solid {ORANGE};
      padding: calc(14px * var(--s)) 18px calc(13px * var(--s)); margin-top: 4px;
    }}
    .remlabel {{
      font-size: 8.5pt; font-weight: bold; letter-spacing: 0.22em;
      text-transform: uppercase; color: {ORANGE}; margin-bottom: 9px;
    }}
    .remember ul {{ margin: 0; padding: 0; list-style: none;
      display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0 18px; }}
    .remember li {{ font-size: calc(10.5pt * var(--s)); line-height: 1.42; }}
    .remember li b {{ color: {ORANGE}; display: block; }}

    /* ── Footer ── */
    .foot {{
      display: flex; justify-content: space-between; align-items: center;
      border-top: 1px solid {RULE}; margin-top: 12px; padding-top: 9px;
      font-size: 9pt; color: {MUTE};
    }}
    .flip {{ font-weight: bold; color: {TEAL}; letter-spacing: 0.04em; }}
    """
    en = dict(EN, footer=footer)
    es = dict(ES, footer=footer)
    body = render_page(en, logo_b64) + render_page(es, logo_b64)
    return (
        "<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\" />"
        "<title>Share Your Assets</title>"
        f"<style>{css}</style></head><body>{body}</body></html>"
    )


def build_pdf(variant):
    html = build_html(variant["footer"])
    ban_check(html, variant["pdf"])  # fail loudly, never ship a banned word
    out = os.path.join(DOCS, variant["pdf"])
    os.makedirs(DOCS, exist_ok=True)
    # The HTML is only Chrome's input, so it goes to a temp dir. Only the PDF
    # belongs in assets/, which is served publicly.
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sheet.html")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write(html)
        subprocess.run([
            CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
            "--print-to-pdf=" + out, "file://" + src,
        ], check=True, capture_output=True)
    print("wrote " + out)
    return out


def build_previews(pdf_path, stem):
    """Page images for the share page. They are the on-page preview AND what the
    Print button sends to the printer, so a teacher never needs a PDF viewer.
    200 dpi keeps printed text crisp without a huge file."""
    os.makedirs(PREVIEW_DIR, exist_ok=True)
    base = os.path.join(PREVIEW_DIR, stem)
    subprocess.run(["pdftoppm", "-jpeg", "-r", "200", "-scale-to-x", "1700",
                    "-scale-to-y", "-1", pdf_path, base], check=True)
    pages = sorted(
        f for f in os.listdir(PREVIEW_DIR)
        if f.startswith(stem + "-") and f.endswith(".jpg")
    )
    for p in pages:
        print("wrote " + os.path.join(PREVIEW_DIR, p))
    return pages


# ── The public standalone page ────────────────────────────────────────────────
TITLE = "Share Your Assets"
BLURB = ("A one page, two sided student handout: how two students share a logo, a color, and a font "
         "style with each other using Creative Cloud Libraries in Adobe Illustrator. English on the "
         "front, Spanish on the back. Built to print and laminate.")


def build_share_page(pdf_name, pages):
    pdf_url = HOST + "/assets/course-documents/" + pdf_name
    prev = [HOST + "/assets/images/share/share-your-assets/" + p for p in pages]
    embed = (
        '&lt;iframe src="' + pdf_url + '" width="100%" height="1100" '
        'style="border:1px solid #cfcfcf;" title="' + TITLE + '"&gt;&lt;/iframe&gt;'
    )

    shots = "".join(
        f'<a class="pv-page" href="{pdf_url}" target="_blank" rel="noopener">'
        f'<img src="{u}" alt="{TITLE} page {i + 1}" />'
        f'<span class="pv-side">{"English Side" if i == 0 else "Spanish Side"}</span></a>'
        for i, u in enumerate(prev)
    )

    css = """
    :root{--t:#00b8b8;--tl:#80e0e0;--gold:#f5b301;}
    *{box-sizing:border-box;}
    body{margin:0;background:#080808;color:#eafeff;font-family:Arial,Helvetica,sans-serif;
      background-image:linear-gradient(180deg,rgba(0,116,116,0.16) 0%,rgba(0,0,0,0) 60%);}
    .wrap{max-width:1180px;margin:0 auto;padding:0 20px 60px;}
    /* Teacher tools bar: same component as the other /share/ pages. */
    .silva-share-bar{border-bottom:1px solid rgba(255,255,255,0.08);background:rgba(0,0,0,0.45);}
    .silva-share-inner{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding:10px 20px;
      max-width:1180px;margin:0 auto;}
    .silva-share-inner .stt-label{font-size:11px;font-weight:700;letter-spacing:0.12em;
      text-transform:uppercase;color:var(--tl);margin-right:4px;}
    .share-btn{font-family:Arial,sans-serif;font-size:12px;font-weight:700;letter-spacing:0.04em;
      color:#eafeff;background:rgba(0,184,184,0.14);border:1px solid rgba(0,184,184,0.55);
      padding:8px 14px;cursor:pointer;border-radius:0;line-height:1.1;transition:background .15s;}
    .share-btn:hover{background:rgba(0,184,184,0.28);}
    .share-btn.ok{background:var(--t);color:#04201f;border-color:var(--t);}
    /* Banner */
    .bn{background-color:#04191a;background-image:linear-gradient(90deg,rgba(3,18,20,0.95) 0%,
      rgba(0,66,68,0.5) 50%,rgba(3,18,20,0.95) 100%);border-top:2px solid var(--t);
      border-bottom:2px solid var(--t);border-left:7px solid var(--t);padding:26px 24px;
      margin:22px 0 24px;text-align:center;}
    .eb{margin:0 0 8px;font-size:11px;font-weight:700;letter-spacing:0.24em;text-transform:uppercase;
      color:var(--tl);}
    .bn h1{margin:0;font-size:30px;line-height:1.15;color:#fff;}
    .rule{height:3px;width:64px;background:var(--t);margin:12px auto 12px;}
    .bn p{margin:0 auto;max-width:720px;font-size:14.5px;line-height:1.6;
      color:rgba(255,255,255,0.74);}
    /* Cards */
    .card{background:linear-gradient(180deg,rgba(0,116,116,0.10) 0%,rgba(0,116,116,0.03) 100%);
      border:1px solid rgba(0,184,184,0.22);border-left:6px solid var(--t);padding:24px;
      margin-bottom:20px;}
    .card.gold{background:linear-gradient(180deg,rgba(245,179,1,0.10) 0%,rgba(245,179,1,0.03) 100%);
      border-color:rgba(245,179,1,0.30);border-left-color:var(--gold);}
    .ch{margin:0 0 4px;font-size:17px;color:var(--tl);letter-spacing:0.01em;}
    .card.gold .ch{color:#ffd166;}
    .chr{height:2px;width:54px;background:var(--t);margin:10px 0 16px;}
    .card.gold .chr{background:var(--gold);}
    .note{margin:0 0 16px;font-size:14px;line-height:1.6;color:rgba(255,255,255,0.72);}
    /* Preview: both sides side by side on wide, stacked on narrow. Equal columns
       so the two page images stay the same size and line up. */
    .pv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;}
    .pv-page{display:block;text-decoration:none;}
    .pv-page img{display:block;width:100%;height:auto;border:1px solid rgba(0,184,184,0.35);
      background:#fff;}
    .pv-side{display:block;margin-top:9px;text-align:center;font-size:11px;font-weight:700;
      letter-spacing:0.18em;text-transform:uppercase;color:var(--tl);}
    @media (max-width:760px){.pv{grid-template-columns:minmax(0,1fr);}}
    /* Action row: equal columns, never a wrapping flex, so buttons stay in line. */
    .acts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:22px;}
    @media (max-width:620px){.acts{grid-template-columns:minmax(0,1fr);}}
    .act{display:flex;align-items:center;justify-content:center;height:48px;padding:0 16px;
      text-decoration:none;font-size:14px;font-weight:700;letter-spacing:0.03em;cursor:pointer;
      background:rgba(255,255,255,0.92);color:#003838;border:0;border-top:3px solid var(--t);
      font-family:Arial,sans-serif;text-align:center;}
    .act.alt{border-top-color:var(--gold);}
    .act:hover{background:#fff;}
    code.block{display:block;white-space:pre-wrap;word-break:break-all;background:rgba(0,0,0,0.5);
      border:1px solid rgba(245,179,1,0.28);padding:14px 16px;font-family:ui-monospace,Menlo,
      monospace;font-size:12.5px;line-height:1.6;color:#ffe9b0;}
    .foot{border-top:1px solid rgba(255,255,255,0.10);margin-top:34px;padding-top:16px;
      font-size:12.5px;color:rgba(255,255,255,0.5);text-align:center;}
    /* PRINT: the page images ARE the handout, so printing this page prints the
       sheet itself. No PDF viewer needed, which is what makes it work on an iPad. */
    @media print{
      @page{size:letter portrait;margin:0;}
      body{background:#fff;}
      .silva-share-bar,.bn,.card.gold,.foot,.acts,.pv-side,.noprint{display:none !important;}
      .wrap{max-width:none;padding:0;margin:0;}
      .card{background:none;border:0;padding:0;margin:0;}
      .pv{display:block;}
      .pv-page{display:block;page-break-after:always;}
      .pv-page:last-child{page-break-after:auto;}
      .pv-page img{width:100%;height:auto;border:0;}
    }
    """

    js = (
        "(function(){"
        "var PDF=" + repr(pdf_url).replace("'", '"') + ";"
        "function flash(b,m){var o=b.getAttribute('data-o')||b.textContent;"
        "b.setAttribute('data-o',o);b.textContent=m;b.classList.add('ok');"
        "setTimeout(function(){b.textContent=b.getAttribute('data-o');"
        "b.classList.remove('ok');},2200);}"
        "function copy(t,b){navigator.clipboard.writeText(t).then(function(){flash(b,'Copied!');})"
        ".catch(function(){window.prompt('Copy this:',t);});}"
        "document.querySelectorAll('[data-act]').forEach(function(b){"
        "b.addEventListener('click',function(e){var a=b.getAttribute('data-act');"
        "if(a==='url'){e.preventDefault();copy(location.href,b);}"
        "else if(a==='html'){e.preventDefault();copy(document.documentElement.outerHTML,b);}"
        "else if(a==='embed'){e.preventDefault();"
        "copy(document.getElementById('embed').textContent,b);}"
        "else if(a==='print'){e.preventDefault();window.print();}"
        "});});"
        "})();"
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{TITLE} | Creative Cloud Libraries | Student Handout</title>
<meta name="description" content="{BLURB}" />
<link rel="icon" type="image/svg+xml" href="{HOST}/logos/CS_Logo_Only.svg" />
<style>{css}</style>
</head>
<body>

<div class="silva-share-bar"><div class="silva-share-inner">
  <span class="stt-label">Teacher tools</span>
  <button type="button" class="share-btn" data-act="url">Copy URL</button>
  <button type="button" class="share-btn" data-act="html">Copy HTML</button>
  <button type="button" class="share-btn" data-act="embed">Copy Embed Code</button>
  <a class="share-btn" href="{pdf_url}" download>Download PDF</a>
  <button type="button" class="share-btn" data-act="print">Print</button>
</div></div>

<div class="wrap">

  <div class="bn">
    <p class="eb">Student Handout &middot; Print &amp; Laminate</p>
    <h1>{TITLE}</h1>
    <div class="rule"></div>
    <p>{BLURB}</p>
  </div>

  <section class="card">
    <h2 class="ch">Preview</h2>
    <div class="chr"></div>
    <p class="note">Print it two sided and flip on the long edge. English lands on the front,
      Spanish on the back. Tap either side to open the full PDF.</p>
    <div class="pv">{shots}</div>
    <div class="acts">
      <a class="act" href="{pdf_url}" download>Download PDF</a>
      <button type="button" class="act" data-act="print">Print Both Sides</button>
      <a class="act alt" href="{pdf_url}" target="_blank" rel="noopener">Open PDF</a>
    </div>
  </section>

  <section class="card gold">
    <h2 class="ch">Embed It In Canvas</h2>
    <div class="chr"></div>
    <p class="note">Paste this into a Canvas page with the HTML editor and the handout appears
      right inside your page.</p>
    <!-- Entity-escaped on purpose: unescaped, the browser builds a REAL iframe here
         instead of showing the code, and the Copy button then copies nothing. -->
    <code class="block" id="embed">{embed}</code>
    <div class="acts">
      <button type="button" class="act alt" data-act="embed">Copy Embed Code</button>
      <button type="button" class="act" data-act="url">Copy Page Link</button>
      <button type="button" class="act" data-act="html">Copy Page HTML</button>
    </div>
  </section>

  <p class="foot">Pioneer Valley High School &middot; Digital Arts &amp; Photography</p>
</div>

<script>{js}</script>
</body>
</html>
"""


def main():
    built = {}
    for v in VARIANTS:
        built[v["key"]] = build_pdf(v)

    shared_pdf = next(v for v in VARIANTS if v["key"] == SHARED_VARIANT)
    pages = build_previews(built[SHARED_VARIANT], "share-your-assets")

    page = build_share_page(shared_pdf["pdf"], pages)
    ban_check(page, "share/share-your-assets/index.html")
    os.makedirs(SHARE_DIR, exist_ok=True)
    out = os.path.join(SHARE_DIR, "index.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(page)
    print("wrote " + out)
    print("live at " + HOST + "/share/share-your-assets/")


if __name__ == "__main__":
    main()
