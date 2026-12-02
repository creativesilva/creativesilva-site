#!/usr/bin/env python3
# Silva Angular Framework - shared chrome for every Canvas module builder.
# One source of truth for the visual system so all modules stay identical:
# combined chip headers, four-color accent system (teal content / orange Downloads /
# purple Resources / gold Deliverables), section cohesion, step-check content icon,
# collapsible 2-column vocab, float-right images that top-align and drop below when narrow.
# Builders do `from silva_framework import *`, keep their own module constants, content
# functions, downloads_block (their files), nav breadcrumb, dots, and the build/ban-guard loop.
# See SILVA_ANGULAR_FRAMEWORK.md section 3.5.
import re, os, hashlib

SITE="https://www.creativesilva.com"

def _asset_ver(relpath):
    # Content hash of a local asset, appended as ?v=<hash> to its <link>/<script> so that a changed
    # stylesheet or script busts the browser cache. Without this, a browser holding an old
    # silva-module.css misses the responsive rules and (e.g.) stacks a float image ABOVE the text on
    # narrow instead of below. The hash changes only when the file changes, so it self-versions.
    try:
        p=os.path.join(os.path.dirname(__file__),"..",relpath)
        return hashlib.md5(open(p,"rb").read()).hexdigest()[:8]
    except Exception:
        return "1"
CSS_VER=_asset_ver("css/silva-module.css")
NAV_VER=_asset_ver("js/silva-nav.js")

def ent(s):
    m={"á":"&aacute;","é":"&eacute;","í":"&iacute;","ó":"&oacute;","ú":"&uacute;",
       "Á":"&Aacute;","É":"&Eacute;","Í":"&Iacute;","Ó":"&Oacute;","Ú":"&Uacute;",
       "ñ":"&ntilde;","Ñ":"&Ntilde;","ü":"&uuml;","¿":"&iquest;","¡":"&iexcl;",
       # en dash maps to a PLAIN HYPHEN, never &ndash;: the dash ban covers the en dash too.
       # 17 builders used to carry a local ent() override purely to correct this; the fix
       # belongs here so the other 25 that use this one cannot emit &ndash; onto a page.
       "“":"&ldquo;","”":"&rdquo;","‘":"&lsquo;","’":"&rsquo;","–":"-","•":"&bull;","×":"&times;"}
    return "".join(m.get(c, c if ord(c)<128 else "&#x{:X};".format(ord(c))) for c in s)

def banner(label,title,subtitle,es_href,es_label,hicon=""):
    # Balanced 3-zone header: logo LEFT, title block CENTERED, controls RIGHT. The left and right
    # zones use EQUAL flex (flex:1 1 120px each) while the center grows hard (flex:100), so the title
    # is truly centered relative to the whole bar instead of being pushed off-center by a wider
    # control cluster. Controls: the short language toggle ("Espanol" / "English", derived from the
    # link direction so it stays small and the header stays balanced) with the white module icon
    # stacked ABOVE it. hicon: optional WHITE module-type icon (photo-walk / your-device / etc.).
    # Canvas-safe (inline flex, no CSS grid / @media). Title clamps down; the row wraps when narrow.
    # Both banners keep a language toggle (Chris, 2026-09-20): EN banner "Espanol" (opens the Spanish
    # accordion via #espanol / fragment auto-open), ES banner "English" (href #top: on the live page
    # the wrap_page script closes the accordion + scrolls to top; in Canvas it scrolls to top, and the
    # accordion strip at the BOTTOM of the open Spanish is the reliable native close).
    es_label = "Espa&ntilde;ol" if es_href == "#espanol" else "English"
    es_btn=(f'<a href="{es_href}" style="display:inline-flex;align-items:center;justify-content:center;background:rgba(0,0,0,0.40);'
      'border:1px solid #00b8b8;color:#a9f2f2;text-decoration:none;padding:8px 18px;font-family:Arial,sans-serif;'
      'font-size:10pt;letter-spacing:0.09em;text-transform:uppercase;white-space:nowrap;">'
      f'<strong>{es_label}</strong></a>')
    hicon_img=(f'<img src="{hicon}" alt="" style="width:40px;height:40px;display:block;" />' if hicon else '')
    controls=f'<div style="display:inline-flex;flex-direction:column;align-items:center;gap:9px;">{hicon_img}{es_btn}</div>'
    return ('<div style="background-color:#04191a;background-image:linear-gradient(90deg,rgba(3,18,20,0.95) 0%,rgba(0,66,68,0.5) 50%,rgba(3,18,20,0.95) 100%);border-top:2px solid #00b8b8;border-right:2px solid #00b8b8;border-bottom:2px solid #00b8b8;border-left:7px solid #00b8b8;box-sizing:border-box;padding:22px 28px 24px;margin:-28px -28px 24px -28px;">'
      '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:14px 18px;">'
      '<div style="flex:1 1 120px;display:flex;justify-content:flex-start;align-items:center;">'
      f'<img src="{SITE}/assets/PV%20LOGO%20NEW.png" alt="Pioneer Valley High School Logo" style="width:clamp(54px,11vw,84px);height:auto;display:block;" /></div>'
      '<div style="flex:100 1 260px;min-width:200px;text-align:center;">'
      f'<div style="margin-bottom:6px;"><span style="font-size:13pt;color:#80e0e0;"><strong>{label}</strong></span></div>'
      f'<div style="color:#ffffff;font-size:clamp(17pt,4.5vw,23pt);line-height:1.1;"><strong>{title}</strong></div>'
      f'<div style="color:rgba(255,255,255,0.82);margin-top:6px;"><span style="font-size:12.5pt;font-style:italic;"><strong>{subtitle}</strong></span></div></div>'
      f'<div style="flex:1 1 120px;display:flex;justify-content:flex-end;align-items:center;">{controls}</div>'
      '</div></div>')

# White header-crown icons (module-type identity in the banner). Rendered from the SVG masters.
HICON_PHOTO_WALK=f"{SITE}/assets/Icons/assignment/photo-walk-white-v1.png"
HICON_YOUR_DEVICE=f"{SITE}/assets/Icons/assignment/your-device-white-v1.png"
HICON_SKETCH=f"{SITE}/assets/Icons/assignment/sketch-white-v2.png"
HICON_REFLECT=f"{SITE}/assets/Icons/assignment/reflection-white-v4.png"
HICON_DESIGN=f"{SITE}/assets/Icons/assignment/design-white-v1.png"

# Camera-settings panel (red camera-kit modules): the on-screen settings mimic + its teaching
# section. quality="RAW" or "JPG" swaps only the Image Quality badge. Canvas-safe fixed 3-col table:
# the box border/fill lives on each <td> so row-equalization makes the boxes equal height, and
# border-spacing gives an even margin around every box. Values from Chris's PSD: shutter 1/500 (the
# one students adjust), aperture F6.3, ISO 100, light meter balanced.
CAMSET_ICON=f"{SITE}/assets/Icons/assignment/camera-settings-v1.svg"
RAW_BADGE=f"{SITE}/assets/Icons/assignment/raw-v2.png"
JPG_BADGE=f"{SITE}/assets/Icons/assignment/jpg-v2.svg"

def capture_panel(quality="RAW", shutter="1/500", aperture="F6.3", iso="100", change_field="shutter", meter_label="Balanced (outdoors)"):
    # LOCKED graphic template. Only the three values (shutter/aperture/iso), which cell wears the
    # "CHANGE THIS" tag + "adjust to balance the light meter" sub (change_field), and the light-meter
    # context label (meter_label, e.g. "Balanced (indoors)" for an indoor module) vary per module.
    # Layout, cells (Shutter / Aperture / ISO / Light Meter / Image Quality) and styling are fixed.
    red="#f90101"
    boxtd=(f'border:2px solid {red};background:rgba(0,0,0,0.55);box-sizing:border-box;'
           'text-align:center;vertical-align:top;padding:14px 12px 16px;')
    def label(t):
        return (f'<div style="font-family:Arial,sans-serif;font-size:9.5pt;letter-spacing:0.14em;'
                f'text-transform:uppercase;color:{red};line-height:1.25;"><strong>{t}</strong></div>')
    def val(v):
        return (f'<div style="font-family:Arial,sans-serif;font-size:24pt;color:#ffffff;line-height:1.05;'
                f'margin-top:9px;"><strong>{v}</strong></div>')
    tag=(f'<div style="position:absolute;top:-13px;left:50%;transform:translateX(-50%);background:{red};'
         'color:#ffffff;font-family:Arial,sans-serif;font-size:8pt;letter-spacing:0.1em;text-transform:uppercase;'
         'padding:3px 10px;white-space:nowrap;"><strong>Change this</strong></div>')
    sub=('<div style="font-family:Arial,sans-serif;font-size:10.5pt;color:#ffb0b0;margin-top:8px;'
         'line-height:1.3;">adjust to balance the light meter</div>')
    _F=[("shutter","Shutter",shutter),("aperture","Aperture",aperture),("iso","ISO",iso)]
    def _cell(key,lbl,v):
        # change_field names the one cell that wears the "CHANGE THIS" tag + the "adjust to balance"
        # sub. The special value "all" tags EVERY exposure cell (any setting is fair game, none off
        # limits); the per-cell sub would then repeat three times, so it is dropped and the section
        # note carries the balancing guidance instead. Passing a specific field keeps the old output.
        ch=(key==change_field) or (change_field=="all"); rel="position:relative;" if ch else ""
        showsub=ch and change_field!="all"
        inner=(tag if ch else "")+label(lbl)+val(v)+(sub if showsub else "")
        return f'<td style="{boxtd}{rel}">{inner}</td>'
    _row1="".join(_cell(k,l,v) for k,l,v in _F)
    labels13=["-3","","-2","","-1","","0","","+1","","+2","","+3"]
    tickcols=""; numcols=""
    for i in range(13):
        tall=(i%2==0); h="17px" if tall else "9px"; c="#ffffff" if tall else "rgba(255,255,255,0.35)"
        tickcols+=(f'<div style="flex:1;text-align:center;"><span style="display:inline-block;width:2px;'
                   f'height:{h};background:{c};"></span></div>')
        n=labels13[i]; inner=(f'<strong>{n}</strong>' if n else '&nbsp;')
        numcols+=(f'<div style="flex:1;text-align:center;font-family:Arial,sans-serif;font-size:9pt;'
                  f'color:rgba(255,255,255,0.65);">{inner}</div>')
    meter=(f'{label("Light Meter")}'
      f'<div style="display:flex;align-items:flex-end;height:19px;margin-top:11px;">{tickcols}</div>'
      f'<div style="display:flex;margin-top:5px;">{numcols}</div>'
      '<div style="text-align:center;margin-top:9px;"><span style="display:inline-block;width:0;height:0;'
      'border-left:8px solid transparent;border-right:8px solid transparent;border-bottom:11px solid #26de78;"></span></div>'
      '<div style="text-align:center;margin-top:6px;font-family:Arial,sans-serif;font-size:9pt;'
      f'letter-spacing:0.12em;text-transform:uppercase;color:#26de78;"><strong>{meter_label}</strong></div>')
    badge=RAW_BADGE if quality=="RAW" else JPG_BADGE
    qalt="RAW image-capture format" if quality=="RAW" else "JPG image-capture format"
    iq=(f'{label("Image Quality")}'
        f'<img src="{badge}" alt="{qalt}" style="height:68px;width:auto;display:block;margin:18px auto 0;" />')
    return (f'<div style="background:linear-gradient(180deg,#0c1010 0%,#050707 100%);border:1px solid rgba(249,1,1,0.35);'
      'padding:0;box-sizing:border-box;max-width:520px;margin:0 auto;">'
      '<table style="width:100%;border-collapse:separate;border-spacing:14px;table-layout:fixed;"><tbody>'
      f'<tr>{_row1}</tr>'
      f'<tr><td colspan="2" style="{boxtd}">{meter}</td><td style="{boxtd}">{iq}</td></tr>'
      '</tbody></table></div>')

def camera_settings_section(es, quality="RAW", shutter="1/500", aperture="F6.3", iso="100", change_field="shutter", activity=None, note=None, extra=""):
    # LOCKED template. Per module, only the three values + change_field + quality + the activity noun
    # (and an optional note override) vary. Defaults reproduce the original photo-walk section byte for
    # byte, so existing modules are unchanged.
    red="#f90101"
    FL={"shutter":("shutter speed","la velocidad del obturador"),"aperture":("aperture","la apertura"),"iso":("ISO","el ISO")}
    fl_en,fl_es=FL.get(change_field,FL["shutter"])
    if es:
        title="Ajustes de C&aacute;mara"
        lead=f"Usa estos ajustes para {activity or 'esta caminata'}. El &uacute;nico ajuste que cambias es {fl_es}, para equilibrar el expos&iacute;metro."
        note_t=note or "Solo cambia el obturador. Si afuera est&aacute; muy brillante, sube la velocidad del obturador. Si est&aacute; muy oscuro, b&aacute;jala, hasta que el expos&iacute;metro quede equilibrado. Adentro, con estos ajustes, el expos&iacute;metro marcar&aacute; subexpuesto y la imagen se ver&aacute; negra: eso es normal. Afuera quedar&aacute; mucho m&aacute;s cerca."
    else:
        title="Camera Settings"
        lead=f"Use these settings for {activity or 'this photo walk'}. The only setting you change is the {fl_en}, to balance the light meter."
        note_t=note or "Change only the shutter. If it is too bright outside, raise the shutter speed. If it is too dark, lower it, until the light meter is balanced. Indoors, with these settings, the light meter will read underexposed and the image will look black: that is expected. Outside it will be much closer."
    lead_html=f'<div style="margin-bottom:14px;line-height:1.7;"><span style="font-size:14pt;color:rgba(255,255,255,0.88);">{lead}</span></div>'
    # overflow:hidden gives the callout its own block-formatting context so its red box wraps BESIDE
    # the floated grid instead of sliding under it (the class-based float is stripped in Canvas, so the
    # float is also set inline below; both are Canvas-safe).
    note_box=f'<div style="background:rgba(249,1,1,0.10);border:1px solid rgba(249,1,1,0.30);border-left:4px solid {red};padding:11px 14px;margin:0;overflow:hidden;font-size:12pt;color:rgba(255,255,255,0.92);line-height:1.55;">{note_t}</div>'
    # Full-width title block (spans the page, gradient fade) like every other section header; the grid
    # floats right with its top tucked under the title block, and the teaching text wraps on the left.
    return (f'<div style="background:linear-gradient(180deg,rgba(249,1,1,0.06) 0%,rgba(249,1,1,0.02) 100%);border:1px solid rgba(249,1,1,0.26);border-left:6px solid {red};padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      + section_header(CAMSET_ICON, title, "#f90101", "#ff8f8f")
      + f'<div class="silva-cfloat" style="float:right;width:50%;min-width:400px;margin:2px 0 16px 30px;">{capture_panel(quality, shutter, aperture, iso, change_field)}</div>'
      + lead_html + note_box
      + (f'<div style="clear:both;border-top:1px solid rgba(249,1,1,0.22);margin-top:22px;padding-top:20px;">{extra}</div>' if extra else '')
      + '</div>')

def own_device_capture(es):
    # OWN-DEVICE capture guidance, styled like the Camera Settings section (red aperture icon +
    # "Camera Settings" title + the red underline) but full-width and NOT expandable: just the
    # verbiage and the JPG badge. Own-device modules (phone / iPad) have no camera kit to dial in,
    # so this replaces the capture_format chip + the camera-kit settings panel: highest quality, JPG.
    red="#f90101"
    if es:
        title="Ajustes de C&aacute;mara"
        body=("Usa tu propio tel&eacute;fono o un iPad. Pon la c&aacute;mara en la mejor calidad de foto y captura en {jpg} "
              "si tu dispositivo lo permite. No necesitas ninguna app especial: la c&aacute;mara normal est&aacute; bien.")
    else:
        title="Camera Settings"
        body=("Use your own phone or an iPad. Set the camera to its highest photo quality and capture in {jpg} "
              "if your device lets you. You do not need a special app: the normal camera is fine.")
    badge=(f'<img src="{CAPFMT_ICON["jpg"]}" alt="JPG" style="height:1.9em;width:auto;vertical-align:middle;margin:0 4px;display:inline-block;" />')
    body=body.replace("{jpg}", badge)
    hdr=(f'<div style="display:flex;align-items:center;gap:12px;background:linear-gradient(90deg,rgba(0,0,0,0.45) 0%,rgba(0,0,0,0.28) 45%,rgba(0,0,0,0) 100%);border-left:5px solid {red};padding:9px 18px 9px 12px;margin-bottom:12px;box-sizing:border-box;">'
      f'<img src="{CAMSET_ICON}" alt="" style="width:44px;height:44px;display:block;flex:0 0 auto;" />'
      f'<span style="font-family:Arial,sans-serif;font-size:17pt;color:#ff8f8f;letter-spacing:0.01em;line-height:1.15;"><strong>{title}</strong></span></div>')
    body_html=f'<div style="line-height:1.7;"><span style="font-size:14pt;color:rgba(255,255,255,0.90);">{body}</span></div>'
    return (f'<div style="background:linear-gradient(180deg,rgba(249,1,1,0.06) 0%,rgba(249,1,1,0.02) 100%);border:1px solid rgba(249,1,1,0.26);border-left:6px solid {red};padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      f'{hdr}{body_html}</div>')

SLIDE_PLACEHOLDER=f"{SITE}/assets/images/shared/slide-deck-placeholder-v1.jpg"
def slide_deck_thumb(pdf_url, es, thumb=None, cap=None):
    # Click-to-open PDF slide deck: a purple cover thumbnail linking to the hosted PDF, which opens
    # as a standalone page in a new tab (native browser PDF viewer handles reading + download).
    # Every module's slide deck uses this. thumb defaults to the shared placeholder until Chris
    # supplies a real cover thumbnail.
    thumb = thumb or SLIDE_PLACEHOLDER
    alt = ("Portada de la presentaci&oacute;n (PDF)" if es else "Slide deck cover (PDF)")
    cap = cap or ("Haz clic para abrir la presentaci&oacute;n. Se abre como PDF en una pesta&ntilde;a nueva, donde puedes verla en pantalla completa y descargarla." if es
                  else "Click to open the slide deck. It opens as a PDF in a new tab, where you can read it full screen and download it.")
    return purple_thumb(pdf_url, thumb, alt, cap)

CONTENT_ICON=f"{SITE}/assets/Icons/assignment/step-check-teal-v3.png"
TYPE_ICON={"overview":f"{SITE}/assets/Icons/assignment/overview-teal-v1.png",
  "photo-walk":f"{SITE}/assets/Icons/assignment/photo-walk-teal-v1.png",
  "edit":f"{SITE}/assets/Icons/assignment/edit-teal-v1.png",
  "reflection":f"{SITE}/assets/Icons/assignment/reflection-teal-v1.png"}
TEAL_BOX='<div style="background:linear-gradient(180deg,rgba(0,116,116,0.10) 0%,rgba(0,116,116,0.03) 100%);border:1px solid rgba(0,184,184,0.22);border-left:6px solid #00b8b8;padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
RESICON=f"{SITE}/assets/Icons/assignment/resources-v1.png"
PURPLE_BOX='<div style="background:linear-gradient(180deg,rgba(139,92,246,0.10) 0%,rgba(139,92,246,0.03) 100%);border:1px solid rgba(139,92,246,0.28);border-left:6px solid #8b5cf6;padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
DL_ICON=f"{SITE}/assets/Icons/assignment/downloads-v1.png"
DELIVER_ICON=f"{SITE}/assets/Icons/assignment/deliverables-v4.png"
STANDARDS_ICON=f"{SITE}/assets/Icons/assignment/standards-v1.svg"
CAPFMT_ICON={"jpg":f"{SITE}/assets/Icons/assignment/jpg-v2.svg","raw":f"{SITE}/assets/Icons/assignment/raw-v2.png"}  # v2 = transparent interior
CAMSET_ICON=f"{SITE}/assets/Icons/assignment/camera-settings-v1.svg"  # red aperture = camera-settings family marker
NEXT_ICON=f"{SITE}/assets/Icons/assignment/next-teal-v2.png"  # teal skip-forward glyph (transparent) = "Up Next" segue marker

def section_header(icon,title,accent,light):
    # COMBINED section header (LOCKED 2026-09-10): one dark rectangle holding the section icon
    # + one big color-coded title, then the short accent rule under it.
    # Full-width title bar: icon + title stay LEFT, the bar spans the card and its dark fill
    # gradients out to transparent on the right (Chris, 2026-09-18). Short accent rule under it.
    return ('<div style="display:flex;align-items:center;gap:12px;background:linear-gradient(90deg,rgba(0,0,0,0.45) 0%,rgba(0,0,0,0.28) 45%,rgba(0,0,0,0) 100%);'
      f'border-left:5px solid {accent};padding:9px 18px 9px 12px;margin-bottom:12px;box-sizing:border-box;">'
      f'<img src="{icon}" alt="" style="width:44px;height:44px;display:block;flex:0 0 auto;" />'
      f'<span style="font-family:Arial,sans-serif;font-size:17pt;color:{light};letter-spacing:0.01em;line-height:1.15;"><strong>{title}</strong></span></div>')

def capture_format(fmt, es=False):
    # Capture-format classifier: the JPG or RAW badge + "Image Capture" label, so students know which
    # format to capture in for this assignment. Section-header-style chip, goes right after the banner
    # on the capture step. Red left-border (#E62429) matches the badge; the icon is a wide format badge.
    icon=CAPFMT_ICON[fmt]
    label="Captura de Imagen" if es else "Image Capture"
    return ('<div style="display:inline-flex;align-items:center;gap:13px;background:rgba(0,0,0,0.40);border-left:5px solid #E62429;padding:8px 18px 8px 12px;margin-bottom:20px;max-width:100%;box-sizing:border-box;">'
      f'<img src="{icon}" alt="{fmt.upper()} image-capture format" style="height:40px;width:auto;display:block;flex:0 0 auto;" />'
      f'<span style="font-family:Arial,sans-serif;font-size:11pt;letter-spacing:0.14em;text-transform:uppercase;color:#ffffff;line-height:1.2;"><strong>{label}</strong></span></div>')

def capture_note(fmt, text, es=False):
    # RED camera-settings callout, highlighted like note() but RED (red = camera settings, LOCKED
    # 2026-09-16). Carries the JPG/RAW capture-format icon inline and lives INSIDE the content section
    # that talks about capturing (not a standalone chip at the top). Use it for a single setting like
    # "capture in JPG"; when a module needs many camera settings, break them into their own section.
    label="Captura de Imagen" if es else "Image Capture"
    # Inline format badge: put a {fmt} token in `text` where the JPG/RAW badge should sit.
    badge=(f'<img src="{CAPFMT_ICON[fmt]}" alt="{fmt.upper()}" '
      'style="height:1.87em;width:auto;vertical-align:middle;margin:0 3px;display:inline-block;" />')
    body=text.replace("{fmt}", badge)
    return ('<div style="display:flex;align-items:center;gap:13px;background:rgba(230,36,41,0.10);'
      'border:1px solid rgba(230,36,41,0.34);border-left:4px solid #E62429;padding:10px 14px;margin:12px 0;">'
      f'<img src="{CAMSET_ICON}" alt="Camera settings" style="height:34px;width:34px;display:block;flex:0 0 auto;" />'
      f'<span style="font-size:12pt;color:rgba(255,255,255,0.92);line-height:1.5;">'
      f'<strong style="letter-spacing:0.05em;text-transform:uppercase;">{label}:</strong> {body}</span></div>')

FLOAT_RE=re.compile(r'<!--FLOAT-->(.*?)<!--/FLOAT-->', re.S)
def _hoist(inner):
    # pull any FLOAT-marked block out of inner so the card can place it in the thumbnail column
    floats="".join(FLOAT_RE.findall(inner))
    return floats, FLOAT_RE.sub("", inner)

def _lay(box_open, chip, inner, floatimg):
    # Card body layout.
    #  - A CONTENT photo (float_right, hoisted) becomes a TRUE right-floated block at ~half card
    #    width: the title chip and body text wrap beside it AND then fill the full width once past
    #    the image bottom (magazine wrap), instead of being trapped in a narrow left column.
    #    `.silva-cfloat` (silva-module.css) drops it to full width under 640px. Bordered callouts
    #    (note/note_orange) carry overflow:hidden so they form a BFC and never slide under the float.
    #  - A resource THUMBNAIL (floatimg: slide deck cover / install video) keeps the compact
    #    two-column flex row, which drops below the text when the page gets narrow (flex-wrap).
    hf, inner = _hoist(inner)
    if hf:
        # Float placed AFTER the chip so its top aligns with the title bar's BOTTOM edge (Chris,
        # 2026-09-18): on desktop it floats right starting just below the title (text wraps to its
        # left and fills under it), and on narrow (silva-module.css drops it to float:none full
        # width) it sits right below the title bar in source order, so it never stacks above the
        # title. Inline float is the stale-stylesheet fallback; the media query !important wins.
        return (box_open + chip
          + f'<div class="silva-cfloat" style="float:right;width:44%;min-width:280px;max-width:520px;margin:12px 0 16px 30px;">{hf}</div>'
          + inner + '</div>')
    if floatimg:
        return (box_open
          + '<div style="display:flex;flex-wrap:wrap;align-items:flex-start;gap:16px 30px;">'
          + f'<div style="flex:1 1 320px;min-width:0;">{chip}{inner}</div>'
          + f'<div style="flex:0 1 360px;">{floatimg}</div>'
          + '</div></div>')
    return box_open + chip + inner + '</div>'

def card(eyebrow,heading,inner,floatimg=""):
    return _lay(TEAL_BOX, section_header(CONTENT_ICON, heading, "#00b8b8", "#80e0e0"), inner, floatimg)

def type_card(kind,label,heading,inner,floatimg=""):
    # FIRST card of a page: teal chip [type icon + type label] then the card's own heading + content
    hd=(f'<div style="margin-bottom:14px;"><span style="font-size:18pt;color:#ffffff;"><strong>{heading}</strong></span></div>' if heading else '')
    return _lay(TEAL_BOX, section_header(TYPE_ICON[kind], label, "#00b8b8", "#80e0e0") + hd, inner, floatimg)

def resources_card(heading,inner,es=False,floatimg=""):
    # PURPLE Resources section: chip [gear icon + "Module Resource: <heading>"] + content.
    label=("Recurso del M&oacute;dulo: " if es else "Module Resource: ")+heading
    return _lay(PURPLE_BOX, section_header(RESICON, label, "#8b5cf6", "#c4b5fd"), inner, floatimg)

def para(t):
    return f'<div style="margin-bottom:14px;line-height:1.72;"><span style="font-size:14pt;color:rgba(255,255,255,0.88);">{t}</span></div>'

def placeholder(label, minh=240):
    return (f'<div style="min-height:{minh}px;border:2px dashed rgba(0,184,184,0.45);background:rgba(0,184,184,0.06);'
      'display:flex;align-items:center;justify-content:center;text-align:center;padding:18px;margin:6px 0 4px;box-sizing:border-box;">'
      f'<span style="font-size:11pt;letter-spacing:0.16em;text-transform:uppercase;color:#80e0e0;line-height:1.5;">{label}</span></div>')

def folder_note(es, area):
    # Every orange downloads block tells students to make a module project folder and move their
    # files from Downloads into OneDrive > {area} > that folder. area = "Photography Folder" (Photo)
    # or "Digital Arts Folder" (Digital Arts).
    if es:
        return ('<div style="margin-top:16px;font-size:12pt;color:rgba(255,255,255,0.82);line-height:1.55;">'
          '<strong style="color:#ffb27c;">Mantente organizado:</strong> crea una carpeta nueva y ll&aacute;mala como este m&oacute;dulo. '
          'Cuando cada archivo termine de descargarse, mu&eacute;velo de tu carpeta de Descargas a '
          f'OneDrive &rarr; {area} &rarr; esa carpeta del proyecto para que todos tus archivos queden juntos.</div>')
    return ('<div style="margin-top:16px;font-size:12pt;color:rgba(255,255,255,0.82);line-height:1.55;">'
      '<strong style="color:#ffb27c;">Stay organized:</strong> make a new folder and name it after this module. '
      'As each file finishes downloading, move it out of your Downloads folder into '
      f'OneDrive &rarr; {area} &rarr; that project folder so all your files stay together.</div>')

def bullets(items, accent="#00b8b8"):
    # accent = the bullet-dot color, so a list inside a purple/orange section stays cohesive with it
    # (defaults to teal, so every existing call is unchanged).
    r=""
    for b,rest in items:
        inner=(f'<strong>{b}</strong> {rest}' if b else rest)
        r+=(f'<div style="margin-bottom:8px;line-height:1.55;"><span style="color:{accent};">&bull;</span> '
            f'<span style="font-size:13.5pt;color:rgba(255,255,255,0.88);">{inner}</span></div>')
    return f'<div style="margin-bottom:6px;">{r}</div>'

def steps(items, accent="#00b8b8"):
    # Numbered how-to list. Badge inherits the parent section's accent (teal by default).
    r=""
    for i,(b,rest) in enumerate(items,1):
        body=(f'<strong>{b}</strong> {rest}' if b else rest)
        r+=('<div style="display:flex;align-items:flex-start;gap:12px;margin-bottom:12px;">'
            f'<span style="flex:0 0 auto;width:26px;height:26px;background:{accent};color:#ffffff;font-size:12pt;line-height:26px;text-align:center;"><strong>{i}</strong></span>'
            f'<span style="min-width:0;overflow-wrap:break-word;font-size:13.5pt;color:rgba(255,255,255,0.88);line-height:1.5;">{body}</span></div>')
    return f'<div style="margin:4px 0 6px;">{r}</div>'

def note_orange(t):
    # ORANGE alert box. Reserve for the own-device fresh-photos integrity notice.
    # overflow:hidden = its own BFC, so it never slides under a right-floated content photo.
    return (f'<div style="background:rgba(255,107,26,0.10);border:1px solid rgba(255,107,26,0.30);border-left:4px solid #FF6B1A;padding:11px 14px;margin:8px 0;overflow:hidden;font-size:12pt;color:rgba(255,255,255,0.90);"><strong>{t}</strong></div>')

def note(t):
    # TEAL note: a callout INSIDE a teal content card, so it matches the section color (cohesion).
    # overflow:hidden = its own BFC, so it never slides under a right-floated content photo.
    return (f'<div style="background:rgba(0,184,184,0.10);border:1px solid rgba(0,184,184,0.30);border-left:4px solid #00b8b8;padding:11px 14px;margin:8px 0;overflow:hidden;font-size:12pt;color:rgba(255,255,255,0.90);"><strong>{t}</strong></div>')

def cs_note_12up(es):
    # STANDARD 12-Up contact-sheet disclaimer (Chris, LOCKED 2026-11-19). The 12-Up ALWAYS holds the
    # student's ENTIRE take: fewer OR more than 12 is fine (Lightroom just adds pages). ONE wording on
    # every 12-Up build card in every module, so students never read the number as a quota.
    if es:
        return note("12-Up es solo el nombre de la plantilla, no un l&iacute;mite. Pon toda tu toma, sea menos o m&aacute;s de 12 (Lightroom agrega p&aacute;ginas si tienes m&aacute;s). Entr&eacute;gala como un JPG de alta resoluci&oacute;n.")
    return note("12-Up is just the template name, not a limit. Put your whole take on it, whether that is fewer or more than 12 (Lightroom just adds pages if you have more). Turn it in as a high-resolution JPG.")

def cs_note_6up(es):
    # STANDARD 6-Up contact-sheet disclaimer (Chris, LOCKED 2026-11-19). The 6-Up holds ONLY the
    # finished images THIS MODULE'S deliverables call for (3, 5, 8, whatever is asked): empty spots are
    # fine. The count comes from the Deliverables, never the template name. ONE wording everywhere.
    if es:
        return note("6-Up es solo el nombre de la plantilla, no un l&iacute;mite. Pon solo tus im&aacute;genes terminadas, la cantidad que piden tus Entregables. Los espacios vac&iacute;os est&aacute;n bien. Entr&eacute;gala como un JPG de alta resoluci&oacute;n.")
    return note("6-Up is just the template name, not a limit. Put in only your finished images, the number your Deliverables ask for. Empty spots are fine. Turn it in as a high-resolution JPG.")

def framed(src,alt):
    return (f'<div style="background:linear-gradient(135deg,#00b8b8 0%,rgba(0,184,184,0.08) 100%);padding:2px;margin:6px 0 4px;">'
      f'<img src="{src}" alt="{alt}" style="display:block;width:100%;height:auto;" /></div>')

def next_up(title, blurb):
    # "Up Next" foreshadow segue that caps the bottom of #top. A proper teal titled panel: a
    # section-header-style title bar carrying the NEXT icon + the full title (e.g. "UP NEXT
    # &middot; STEP 01 - Capture &amp; Submit"), then a one-line glimpse of what is ahead. No arrow
    # glyph (Chris, 2026-09-20). Non-last pages point to the next step; a module's LAST page
    # foreshadows the next module, or reads "MODULE COMPLETE" when nothing follows.
    return ('<div style="background:linear-gradient(180deg,rgba(0,116,116,0.14) 0%,rgba(0,116,116,0.04) 100%);border:1px solid rgba(0,184,184,0.28);border-left:6px solid #00b8b8;padding:22px 26px 24px;margin-top:30px;overflow:hidden;">'
      + section_header(NEXT_ICON, title, "#00b8b8", "#80e0e0")
      + f'<div style="font-size:12.5pt;line-height:1.6;color:rgba(255,255,255,0.85);">{blurb}</div></div>')

def float_right(src,alt,cap=""):
    # Teal-framed content photo. FLOAT-marked so a card hoists it into the thumbnail column
    # (top-aligned with the title chip, drops below when narrow). Caption is optional: with an
    # empty caption no caption line is emitted (no stray empty div under the image).
    capdiv=(f'<div style="font-size:10.5pt;color:#80e0e0;text-align:center;margin-top:6px;opacity:0.9;line-height:1.4;">{cap}</div>' if cap else '')
    return ('<!--FLOAT-->'
      f'<div style="background:linear-gradient(135deg,#00b8b8 0%,rgba(0,184,184,0.08) 100%);padding:2px;"><img src="{src}" alt="{alt}" style="display:block;width:100%;height:auto;" /></div>'
      + capdiv
      + '<!--/FLOAT-->')

CAL_EMBED_URL=f"{SITE}/assets/embeds/module-calendar.html"
def due_calendar(due, es=False, w=340, h=420):
    # Live module due-date calendar as a right-floated block: green = today, red = due,
    # a translucent green-to-red band fills the days between, and it counts down before the
    # date then up after it. Embedded via <iframe> so the JS stays live INSIDE Canvas (same
    # mechanism as the school-day card). .silva-cfloat drops it full width under 640px, so the
    # copy in its card wraps beside it on desktop and stacks under it on a phone.
    lang="es" if es else "en"
    title="Calendario de entrega del m&oacute;dulo" if es else "Module due-date calendar"
    iframe=(f'<iframe src="{CAL_EMBED_URL}?due={due}&amp;lang={lang}" title="{title}" '
      f'width="100%" height="{h}" scrolling="no" loading="lazy" '
      f'style="border:0;display:block;max-width:{w}px;margin:0 auto;"></iframe>')
    return (f'<div class="silva-cfloat" style="float:right;width:{w}px;max-width:100%;'
      f'margin:2px 0 16px 30px;">{iframe}</div>')

def due_calendar_card(due, es=False):
    # Reusable "When It Is Due" section for a module Overview: floats the live calendar and
    # wraps plain-language copy that teaches the color code. One line per module builder.
    cal=due_calendar(due, es)
    if es:
        body=(cal
          + para("Termina para el d&iacute;a <strong>rojo</strong>. Esa es la fecha de entrega.")
          + para("El d&iacute;a <strong>verde</strong> es hoy. Los d&iacute;as entre medio te muestran cu&aacute;nto tiempo te queda.")
          + para("El n&uacute;mero baja solo cada d&iacute;a, as&iacute; que siempre es correcto."))
        return card("Aprende &middot; tu fecha de entrega","Cu&aacute;ndo Se Entrega", body)
    body=(cal
      + para("Finish by the <strong>red</strong> day. That is the due date.")
      + para("The <strong>green</strong> day is today. The days in between show how much time you have left.")
      + para("The number counts down on its own each day, so it is always right."))
    return card("Learn &middot; your deadline","When It Is Due", body)

def purple_thumb(href,src,alt,cap):
    # Purple-framed clickable thumbnail for a Resources card (slide deck, install video); new tab.
    return (f'<a href="{href}" target="_blank" rel="noopener" style="display:block;background:linear-gradient(135deg,#8b5cf6 0%,rgba(139,92,246,0.08) 100%);padding:2px;">'
      f'<img src="{src}" alt="{alt}" style="display:block;width:100%;height:auto;" /></a>'
      f'<div style="font-size:10.5pt;color:#c4b5fd;text-align:center;margin-top:6px;opacity:0.9;line-height:1.4;">{cap}</div>')

def dl_link(url,label,download=True,row=False):
    if download:
        mgn='margin:0;' if row else 'margin:0 10px 8px 0;'
        return (f'<a href="{url}" download style="display:inline-block;text-decoration:none;background:#FF6B1A;color:#ffffff;padding:11px 22px;border-top:2px solid #ffb27c;font-size:11pt;letter-spacing:0.04em;{mgn}"><strong>{label}</strong></a>')
    return (f'<a href="{url}" target="_blank" rel="noopener" style="display:inline-block;text-decoration:none;background:rgba(255,255,255,0.92);color:#003838;padding:10px 20px;border-top:2px solid #00b8b8;font-size:11pt;letter-spacing:0.04em;margin:0 10px 10px 0;"><strong>{label}</strong></a>')

def reslink(url,label):
    # External reference / read link, styled for a PURPLE Resources card (cream button, purple top
    # accent). Batch several under one resources_card when they belong to the same step.
    return (f'<a href="{url}" target="_blank" rel="noopener" style="display:inline-block;text-decoration:none;background:rgba(255,255,255,0.92);color:#2a1a4a;padding:10px 20px;border-top:2px solid #8b5cf6;font-size:11pt;letter-spacing:0.04em;margin:0 10px 10px 0;"><strong>{label}</strong></a>')

def dl_row(url,label):
    return ('<div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:8px;">'
      f'<img src="{DL_ICON}" alt="" style="width:42px;height:42px;flex:0 0 auto;display:block;" />'
      + dl_link(url,label,row=True) + '</div>')

def vocab_grid(quiz_label, quiz_body, terms, es=None):
    # Key Words is a PURPLE Resource (vocab is technically a resource). Collapsible accordion: each
    # term is a native <details> the student taps to reveal the definition. TWO columns (flex-wrap)
    # on iPad/desktop, one column when narrow. Native <details>, no JS: works on the linked page
    # view. NOTE: Canvas's paste sanitizer strips <details>, so use it on LINKED modules.
    # Language: caller may pass es= explicitly (so the eyebrow need not contain "Examen");
    # otherwise fall back to the legacy detection so every existing caller is unchanged.
    es = ("Examen" in quiz_label) if es is None else es
    hint = "Toca una palabra para abrir su significado." if es else "Tap a word to open its meaning."
    note_box=('<div style="background:rgba(139,92,246,0.10);border:1px solid rgba(139,92,246,0.30);border-left:4px solid #8b5cf6;padding:12px 16px;margin-bottom:14px;">'
      f'<div style="font-size:9.5pt;letter-spacing:0.2em;text-transform:uppercase;color:#c4b5fd;margin-bottom:5px;"><strong>{quiz_label}</strong></div>'
      f'<div style="font-size:12pt;color:rgba(255,255,255,0.90);line-height:1.5;">{quiz_body}</div></div>')
    hintline=f'<div style="font-size:10.5pt;color:#c4b5fd;margin-bottom:12px;opacity:0.9;">&#9662; {hint}</div>'
    items=""
    for n,(term,defn) in enumerate(terms,1):
        items+=('<details style="flex:1 1 45%;min-width:260px;background:linear-gradient(135deg,#8b5cf6 0%,rgba(139,92,246,0.08) 100%);padding:2px;">'
          '<summary style="background:linear-gradient(135deg,#241d3a 0,#241d3a 30px,#140f24 30px,#140f24 100%);padding:12px 14px;cursor:pointer;">'
          f'<span style="font-size:12pt;color:#c4b5fd;"><strong>{n:02d}</strong></span> '
          f'<span style="font-size:12.5pt;color:#ffffff;"><strong>{term}</strong></span></summary>'
          f'<div style="padding:12px 14px 8px;font-size:11pt;line-height:1.55;color:rgba(255,255,255,0.85);">{defn}</div>'
          '</details>')
    return note_box+hintline+f'<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:flex-start;">{items}</div>'

def deliverables_box(es,items,files=None):
    # GOLD deliverables section, chip header (icon LEFT), at the TOP of the step. Opens with a
    # forecast, then the turn-in bullets. Title shows the FILE COUNT (Chris 2026-10-22): e.g.
    # "DELIVERABLES / TURN IN 2 FILES". Defaults to the number of bullets; pass files= when a single
    # bullet is actually several files (e.g. "3 storyboard pages").
    n = files if files is not None else len(items)
    if es:
        title = f"ENTREGABLES &middot; ENTREGA {n} ARCHIVO" + ("S" if n != 1 else "")
    else:
        title = f"DELIVERABLES &middot; TURN IN {n} FILE" + ("S" if n != 1 else "")
    lead=("Trabaja cada tarea de esta p&aacute;gina para terminar bien este paso. Cada paso de este m&oacute;dulo tiene su propia calificaci&oacute;n, as&iacute; que entrega lo siguiente:" if es
          else "Work through every task on this page to finish this step the right way. Each step in this module gets its own grade, so turn in the work below:")
    lis=""
    for b,rest in items:
        lis+=('<div style="margin-bottom:6px;line-height:1.5;"><span style="color:#f5b301;">&bull;</span> '
              f'<span style="font-size:13pt;color:rgba(255,255,255,0.90);"><strong>{b}</strong> {rest}</span></div>')
    return ('<div style="background:linear-gradient(180deg,rgba(245,179,1,0.12) 0%,rgba(245,179,1,0.03) 100%);border:1px solid rgba(245,179,1,0.35);border-left:6px solid #f5b301;padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      + section_header(DELIVER_ICON, title, "#f5b301", "#ffd166")
      + f'<div style="font-size:13pt;color:#ffffff;margin-bottom:10px;line-height:1.5;">{lead}</div>'
      + f'{lis}</div>')

def standards_box(es, aligns):
    # GREEN CTE-standards alignment. A collapsible bar (native <details>, like vocab_grid) that
    # expands to the CDE Model Curriculum Standards this module builds. Green #26de78 + the award
    # icon. Works on the linked/standalone module view; Canvas's paste sanitizer strips <details>,
    # same caveat as vocab. `aligns` = list of dicts: code, en_title/es_title, en_desc/es_desc,
    # en_tier/es_tier (optional). Green is the 5th accent (teal/orange/purple/gold/green-standards).
    title = "EST&Aacute;NDARES CTE" if es else "CTE STANDARDS"
    lead  = ("Toca para ver los est&aacute;ndares que construyes en este m&oacute;dulo." if es
             else "Tap to see the standards this module builds.")
    rows=""
    for a in aligns:
        t=a.get("es_title") if es else a.get("en_title")
        d=a.get("es_desc") if es else a.get("en_desc")
        tier=(a.get("es_tier") if es else a.get("en_tier")) or ""
        tiertag=(f'<span style="font-size:9pt;letter-spacing:0.1em;text-transform:uppercase;color:#7bf0a8;">{tier}</span>' if tier else "")
        rows+=('<div style="margin-bottom:12px;line-height:1.5;">'
          '<div style="display:flex;align-items:baseline;gap:9px;flex-wrap:wrap;">'
          f'<span style="display:inline-block;background:#26de78;color:#04160c;font-size:9.5pt;font-weight:bold;letter-spacing:0.04em;padding:2px 8px;white-space:nowrap;">{a["code"]}</span>'
          f'<span style="font-size:12.5pt;color:#ffffff;"><strong>{t}</strong></span>{tiertag}</div>'
          f'<div style="font-size:11pt;color:rgba(255,255,255,0.82);margin-top:3px;">{d}</div></div>')
    # Title bar IDENTICAL to section_header / Download Your Files (Chris, 2026-09-20): one compact
    # full-width gradient bar (same 90deg gradient, same size, same translucency, NO extra opaque box
    # layered on top), icon + custom green arrow + title on the left, the "Tap to see..." lead riding
    # after the title over the faded gradient, then the 60px accent rule under it. Wrapped in
    # <details> to stay collapsible; display:block on the summary suppresses the native left marker
    # inline (no CSS, Canvas-safe). The arrow is static (Canvas allows no CSS/JS); tap still toggles.
    bar = ('<div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;'
      'background:linear-gradient(90deg,rgba(0,0,0,0.45) 0%,rgba(0,0,0,0.28) 45%,rgba(0,0,0,0) 100%);'
      'border-left:5px solid #26de78;padding:9px 18px 9px 12px;box-sizing:border-box;">'
      f'<img src="{STANDARDS_ICON}" alt="" style="width:44px;height:44px;display:block;flex:0 0 auto;" />'
      '<span style="flex:0 0 auto;color:#26de78;font-size:15pt;line-height:1;">&#9656;</span>'
      f'<span style="flex:0 0 auto;font-family:Arial,sans-serif;font-size:17pt;color:#7bf0a8;letter-spacing:0.01em;line-height:1.15;"><strong>{title}</strong></span>'
      f'<span style="font-size:12.5pt;color:rgba(255,255,255,0.92);margin-left:6px;">{lead}</span>'
      '</div>')
    # Summary padding-left/right = 30px so the bar's left edge lands at (details border 6px + 30px) =
    # 36px, exactly matching a section_header inside a 30px-padded box (Download Your Files). Without
    # this the CTE bar sat 12px too far left of the other title blocks (Chris, 2026-09-20).
    return ('<details class="silva-standards" style="background:linear-gradient(180deg,rgba(38,222,120,0.12) 0%,rgba(38,222,120,0.03) 100%);border:1px solid rgba(38,222,120,0.35);border-left:6px solid #26de78;margin-bottom:24px;overflow:hidden;">'
      '<summary style="display:block;padding:14px 30px;cursor:pointer;">'
      + bar +
      '</summary>'
      f'<div style="padding:8px 30px 22px;">{rows}</div></details>')

def lang_accordion(es):
    # Spanish tucked into a collapsed <details> so the page reads at a normal length for students who
    # do not need it (Chris, 2026-09-19). Default closed: only the teal language STRIP shows; opening
    # reveals the whole Spanish assignment. This shrinks the pasted #top block, so Canvas's submit
    # button sits far closer. Canvas keeps <details> intact (Chris 2026-09-19).
    #   The strip is the <summary> and carries an ESPANOL chip + arrow + title on the left and an
    #   ENGLISH button on the right. The <details> uses flex column-reverse, so the strip sits at the
    #   BOTTOM of the OPEN Spanish (and right after the English content when collapsed). Tapping the
    #   strip toggles: collapsed -> opens; open -> collapses back to English. Because the close is a
    #   native <summary> tap, it works in Canvas with NO JS (Chris, 2026-09-20). The EN banner
    #   "Espanol" button also opens it via #espanol (fragment auto-open in Canvas), and the ES banner
    #   "English" button (#top) closes it on the live page. The wrap_page script adds smooth scroll:
    #   open -> scroll to the Spanish; close -> scroll to the top. scroll-margin-top clears the nav.
    title = "Ver esta tarea en espa&ntilde;ol"
    hint  = "Toca para abrir la versi&oacute;n en espa&ntilde;ol de esta tarea."
    chip  = ('<span style="display:inline-flex;align-items:center;background:#00b8b8;color:#04201f;font-family:Arial,sans-serif;'
      'font-size:10.5pt;font-weight:bold;letter-spacing:0.12em;padding:4px 11px;white-space:nowrap;">ESPA&Ntilde;OL</span>')
    arrow = '<span style="flex:0 0 auto;color:#00b8b8;font-size:14pt;line-height:1;">&#9656;</span>'
    en_btn = ('<span style="display:inline-flex;align-items:center;justify-content:center;flex:0 0 auto;margin-left:auto;'
      'background:rgba(0,0,0,0.40);border:1px solid #00b8b8;color:#a9f2f2;padding:8px 18px;font-family:Arial,sans-serif;'
      'font-size:10pt;letter-spacing:0.09em;text-transform:uppercase;white-space:nowrap;"><strong>English</strong></span>')
    return ('<details class="silva-langbar" style="margin:14px 0 0;scroll-margin-top:96px;display:flex;flex-direction:column-reverse;'
      'border:1px solid rgba(0,184,184,0.45);border-left:6px solid #00b8b8;'
      'background:linear-gradient(180deg,rgba(0,116,116,0.16) 0%,rgba(0,116,116,0.05) 100%);overflow:hidden;">'
      '<summary style="cursor:pointer;color:#00b8b8;line-height:1.25;padding:16px 20px;box-sizing:border-box;list-style:none;'
      'display:flex;align-items:center;gap:14px;flex-wrap:wrap;'
      'background:linear-gradient(90deg,rgba(0,0,0,0.48) 0%,rgba(0,0,0,0.28) 45%,rgba(0,0,0,0) 100%);">'
      '<span style="flex:1 1 260px;min-width:0;">'
      '<span style="display:inline-flex;align-items:center;gap:12px;vertical-align:middle;flex-wrap:wrap;">'
      + chip + arrow +
      f'<span style="font-family:Arial,sans-serif;font-size:15.5pt;color:#ffffff;"><strong>{title}</strong></span></span>'
      f'<span style="display:block;font-size:11pt;color:rgba(255,255,255,0.72);margin-top:7px;">{hint}</span>'
      '</span>'
      + en_btn +
      '</summary>'
      '<div id="espanol" style="scroll-margin-top:96px;"><div style="padding:28px 28px 40px;">'+es+'</div></div>'
      '</details>')

def top_wrap(en,es):
    return ('<div id="top" style="width:100%;margin:0 auto;font-family:Arial,sans-serif;color:#ffffff;background-color:#080808;'
      "background-image:linear-gradient(180deg,rgba(8,8,8,0.97) 0%,rgba(0,56,56,0.94) 50%,rgba(8,8,8,0.97) 100%),"
      f"url('{SITE}/assets/PV_Panther_Watermark.png');"
      'background-position:center center,center center;background-repeat:no-repeat,no-repeat;background-attachment:fixed,fixed;overflow:hidden;">'
      '<div style="padding:28px 28px 40px;">'+en+'</div>'
      + lang_accordion(es) +
      '</div>')

def dot(href,label,title,active,module=False):
    if active: return f'<span class="sdot sdot-active" title="{title}">{label}</span>'
    cls="sdot sdot-link sdot-module" if module else "sdot sdot-link"
    return f'<a href="{href}" class="{cls}" title="{title}">{label}</a>'

def wrap_page(title,nav_inner,top_html,bottom):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <link rel="icon" type="image/svg+xml" href="https://www.creativesilva.com/logos/CS_Logo_Only.svg" />
  <link rel="apple-touch-icon" sizes="180x180" href="https://www.creativesilva.com/logos/CS_AppIcon_180.png" />
  <style>:root {{ --course-accent: #007474; }}</style>
  <link rel="stylesheet" href="/css/silva-module.css?v={CSS_VER}" />
</head>
<body>
  <nav class="silva-nav" aria-label="Module navigation">
    <div class="silva-nav-inner">
{nav_inner}
      <div class="silva-nav-div"></div>
      <button class="silva-copy-btn silva-url-btn" onclick="silvaCopyURL()" aria-label="Copy this page URL to clipboard">&#128203; Copy URL</button>
      <button class="silva-copy-btn" onclick="silvaCopyHTML()" aria-label="Copy Canvas HTML to clipboard">&#128203; Copy Canvas HTML</button>
      <button class="silva-download-btn" onclick="silvaDownloadHTML()" aria-label="Download Canvas HTML as file">&#128229; Download HTML</button>
    </div>
  </nav>
  <div class="silva-page">
  <div id="silva-module-content">
  {top_html}
  </div>
  {bottom}
  </div>
  <script>
    function silvaCopyHTML() {{ var el=document.getElementById('top'); navigator.clipboard.writeText(el.outerHTML).then(function(){{var b=document.querySelector('.silva-copy-btn');b.textContent='\\u2713 Copied!';b.classList.add('copied');setTimeout(function(){{b.innerHTML='&#128203; Copy Canvas HTML';b.classList.remove('copied');}},2500);}}).catch(function(){{alert('Copy failed. Select the source manually.');}}); }}
    function silvaDownloadHTML() {{ var el=document.getElementById('top'); var blob=new Blob([el.outerHTML],{{type:'text/html'}}); var url=URL.createObjectURL(blob); var a=document.createElement('a'); a.href=url; a.download=location.pathname.split('/').pop().replace('.html','')+'-canvas.html'; document.body.appendChild(a); a.click(); document.body.removeChild(a); URL.revokeObjectURL(url); }}
    function silvaCopyURL() {{ navigator.clipboard.writeText(location.href).then(function(){{var b=document.querySelector('.silva-url-btn');b.textContent='\\u2713 Copied!';b.classList.add('copied');setTimeout(function(){{b.innerHTML='&#128203; Copy URL';b.classList.remove('copied');}},2500);}}).catch(function(){{alert('Copy failed. Copy the address bar manually.');}}); }}
    /* Language toggle (Chris, 2026-09-20): "Espanol" opens the Spanish accordion + smooth-scrolls
       to it; "English" closes it + scrolls to top. Lives outside #top, so it is NOT pasted into
       Canvas (there the browser still auto-opens the accordion when you jump to #espanol inside it). */
    (function(){{
      var lang=document.querySelector('details.silva-langbar');
      if(!lang){{return;}}
      lang.addEventListener('toggle',function(){{
        if(lang.open){{requestAnimationFrame(function(){{lang.scrollIntoView({{behavior:'smooth',block:'start'}});}});}}
        else{{requestAnimationFrame(function(){{window.scrollTo({{top:0,behavior:'smooth'}});}});}}
      }});
      function bind(sel,op){{var ls=document.querySelectorAll(sel);for(var i=0;i<ls.length;i++){{ls[i].addEventListener('click',function(e){{e.preventDefault();lang.open=op;}});}}}}
      bind('#top a[href="#espanol"]',true);
      bind('#top a[href="#top"]',false);
    }})();
  </script>
  <script src="/js/silva-nav.js?v={NAV_VER}"></script>
</body>
</html>
'''

# Words we never write ourselves (Chris, clarified 2026-12-01). This is HIS preference,
# not a district or legal rule: in a school setting he does not want to contribute to the
# use of these words. Build-breaking, so our own copy stays clean.
BAN_HARD = ["shoot", "shooting", "shot", "shots", "shoots"]

# Preferred wording, NOT a violation. "screenshot" is fine; "screen capture" just reads
# better, so the guard nudges and carries on instead of failing the build.
BAN_PREFER = {"screenshot": "screen capture", "screenshots": "screen captures"}

# Substrings ban_check ignores before scanning. Three kinds only:
#   1. Manufacturer menu names. A maker's real menu name, e.g. Canon's "Shooting" menu,
#      used ONLY as the literal manufacturer term, never in our own prose.
#   2. Quoted third-party titles and source material. Adobe Classroom in a Book, articles
#      and other educational content use "shoot" and "compose a shot", and quoting them
#      accurately is fine. Add a title here when a module cites one.
#   3. Existing asset and page FILENAMES, the gray area: rename when practical. These are
#      live and linked from Canvas, so renaming would 404 the student copies (Council Log
#      ENTRY 013). They stay until a rename is paired with its Canvas update.
BAN_ALLOW = [
    "shooting tab",
    "shooting menu",
    "step3-shoot-contact.html",
    "pano-raw-folder-screenshot.png",   # live asset name; nothing to reword, so skip the nudge
]


def ban_check(html, fname, strict=True):
    """Shared guard: no em dashes, none of BAN_HARD in our own copy.

    Raises AssertionError naming the offending word and file, so a builder fails loudly
    instead of quietly writing one onto a student page. BAN_PREFER words only print a
    nudge. Pass strict=False to downgrade everything to a warning.
    """
    problems = []
    if "—" in html or "&mdash;" in html:
        problems.append("em dash")
    low = html.lower()
    for allow in BAN_ALLOW:
        low = low.replace(allow, "")
    for w in BAN_HARD:
        if re.search(r'\b' + w + r'\b', low):
            problems.append(f"banned '{w}'")
    # nudges, never fatal
    for w, better in BAN_PREFER.items():
        if re.search(r'\b' + w + r'\b', low):
            print(f"  note: {fname} uses '{w}'; '{better}' reads better")
    if problems:
        msg = ", ".join(problems) + " in " + fname
        if strict:
            raise AssertionError(msg)
        print("  WARNING: " + msg)
