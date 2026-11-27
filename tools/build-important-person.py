#!/usr/bin/env python3
# Photography 1A - Module 11  /  Photography 2A - Module 10: The Important Person Project.
# Tell the story of a person who positively impacted your life, in a 3-image series:
#   Image 1 = a PORTRAIT of the person; Images 2 and 3 = two SUPPORTING images of them in action,
#   doing or demonstrating what they do.
# TWO PAGES NOW (more steps appended over the coming weeks):
#   Overview (Step 01, read only: NO downloads, NO reflection document) + Step 02 Choose Your Person
#   (a JOURNAL writing exercise: brainstorm 3 candidate people and 3 reasons for each as to why you
#   are considering them; turned in as a JPG photo of the journal page captured with the school
#   student iPad, the class "scan"). Bilingual EN/ES, 5th-grade. Dark teal angular framework via
#   silva_framework. ALL images gated OFF (HAVE_*=False) so every slot renders NOTHING, no
#   placeholder boxes, until Chris supplies art and flips the flag. Concept + writing module, so NO
#   camera-settings panel and NO own-device fresh-photos note (no capture happens yet). When later
#   capture/edit/reflection steps are added, keep the slug, pages:N in curriculum.html, and the
#   silva-nav.js SILVA_MODULES + pager arrays in sync, then re-run the image catalog.
import os
from silva_framework import *   # shared angular chrome: banner, cards, sections, vocab, deliverables

ROOT="/Users/riva/RIVA_CODE/01_CREATIVE_Coding/creativesilva-site"
AREA="Photography Folder"
# White header-crown for the overview (a camera photography project). Step 02 is a writing exercise,
# so it wears the sketch/handwork crown instead.
HICON_CAMERA_KIT=f"{SITE}/assets/Icons/assignment/camera-kit-white-v1.png"

# Local ent: accents -> entities AND en-dash -> plain hyphen (never emit &ndash;, per the hard dash ban).
def ent(s):
    m={"á":"&aacute;","é":"&eacute;","í":"&iacute;","ó":"&oacute;","ú":"&uacute;",
       "Á":"&Aacute;","É":"&Eacute;","Í":"&Iacute;","Ó":"&Oacute;","Ú":"&Uacute;",
       "ñ":"&ntilde;","Ñ":"&Ntilde;","ü":"&uuml;","¿":"&iquest;","¡":"&iexcl;",
       "“":"&ldquo;","”":"&rdquo;","‘":"&lsquo;","’":"&rsquo;","–":"-","•":"&bull;","×":"&times;"}
    return "".join(m.get(c, c if ord(c)<128 else "&#x{:X};".format(ord(c))) for c in s)

# Every image slot starts OFF. Flip to True (and drop the file in assets/images/<course>/important-person/)
# when the art is ready, then re-run this builder.
HAVE_HEADER=False    # OFF (Chris 2026-10-21): took down the Silva + Garcia celebration-dinner header image. The "A Note From Mr. Silva" card stays (reworded to no longer reference the photo). assets/images/<course>/important-person/header-v1.jpg
HAVE_S2_FLOAT=True   # ON: the B&W Mr. Garcia headshot, same reframe (Mr. Silva's example, not the turn-in standard). assets/images/<course>/important-person/journal-float-v1.jpg
HAVE_S3_FLOAT=False  # Step 03 storyboard float (none supplied yet), assets/images/<course>/important-person/storyboard-float-v1.jpg
HAVE_S5_FLOAT=False  # Step 05 capture float (none supplied yet), assets/images/<course>/important-person/capture-float-v1.jpg
HAVE_S6_FLOAT=False  # Step 06 cull/edit float (none supplied yet), assets/images/<course>/important-person/cull-float-v1.jpg
HAVE_S7_FLOAT=False  # Step 07 present float (none supplied yet), assets/images/<course>/important-person/present-float-v1.jpg
HAVE_DECK_PREVIEW=True  # the 2x2 PowerPoint-template preview montage on Step 07, assets/images/important-person/deck-preview-<course>-v1.jpg
# Contact-sheet presets are installed once (Image Series module); same install video, so a student
# who does not have the 12-Up preset yet can add it.
CS_INSTALL_VIDEO="https://vimeo.com/1164128764/e1842e523e?share=copy&amp;fl=sv&amp;fe=ci"

STANDARDS=[
  {"code":"SA.17.2","en_tier":"Studio Arts","es_tier":"Artes de Estudio",
   "en_title":"Visual Communication &amp; Storytelling","es_title":"Comunicaci&oacute;n Visual y Narrativa",
   "en_desc":"You plan and tell a true, honest story that honors a real person, told as a three image photo essay.",
   "es_desc":"Planeas y cuentas una historia verdadera y honesta que honra a una persona real, contada como un ensayo fotogr&aacute;fico de tres im&aacute;genes."},
  {"code":"SA.17.1","en_tier":"Studio Arts","es_tier":"Artes de Estudio",
   "en_title":"Art &amp; Design Fundamentals","es_title":"Fundamentos de Arte y Dise&ntilde;o",
   "en_desc":"You use framing, angle, light, and background to make each image strong and full of feeling.",
   "es_desc":"Usas el encuadre, el &aacute;ngulo, la luz y el fondo para que cada imagen sea fuerte y llena de sentimiento."},
  {"code":"SA.17.5","en_tier":"Studio Arts","es_tier":"Artes de Estudio",
   "en_title":"Pre-Production &amp; Planning","es_title":"Preproducci&oacute;n y Planeaci&oacute;n",
   "en_desc":"You plan your photo essay intentionally: you choose your subject and storyboard your three images before you capture them.",
   "es_desc":"Planeas tu ensayo fotogr&aacute;fico de forma intencional: eliges tu sujeto y haces el storyboard de tus tres im&aacute;genes antes de capturarlas."},
  {"code":"SA.17.8","en_tier":"Studio Arts","es_tier":"Artes de Estudio",
   "en_title":"Documentary &amp; Photojournalism","es_title":"Documental y Fotoperiodismo",
   "en_desc":"You work like a photojournalist: you capture real, honest moments and present a finished essay that moves the viewer.",
   "es_desc":"Trabajas como fotoperiodista: capturas momentos reales y honestos y presentas un ensayo terminado que conmueve a quien lo ve."},
]

VOCAB_EN=[
 ("Subject","The person you photograph. In this project, your subject is your important person."),
 ("Photo Essay","A set of photos that work together to tell one true story. Yours is a three image essay that honors your person."),
 ("Photojournalism","Telling a real, honest story with your camera. You capture true moments as they happen, not posed or faked."),
 ("Environmental Portraiture","Photographing a person in their own space or at work, so the surroundings help tell who they are. Your Image 1 is an environmental portrait."),
 ("Candid","A natural, unposed photo taken while a person is busy doing something, not looking at the camera."),
 ("Composition","How you arrange everything inside the frame: where your person sits, what is behind them, and what you leave out."),
]
VOCAB_ES=[
 ("Subject (Sujeto)","La persona que fotograf&iacute;as. En este proyecto, tu sujeto es tu persona importante."),
 ("Photo Essay (Ensayo Fotogr&aacute;fico)","Un grupo de fotos que juntas cuentan una sola historia verdadera. El tuyo es un ensayo de tres im&aacute;genes que honra a tu persona."),
 ("Photojournalism (Fotoperiodismo)","Contar una historia real y honesta con tu c&aacute;mara. Capturas momentos verdaderos tal como pasan, sin pose y sin fingir."),
 ("Environmental Portraiture (Retrato Ambiental)","Fotografiar a una persona en su propio espacio o en su trabajo, para que el entorno ayude a contar qui&eacute;n es. Tu Imagen 1 es un retrato ambiental."),
 ("Candid (Espont&aacute;nea)","Una foto natural y sin pose, tomada mientras la persona hace algo, sin mirar a la c&aacute;mara."),
 ("Composition (Composici&oacute;n)","C&oacute;mo acomodas todo dentro del encuadre: d&oacute;nde est&aacute; tu persona, qu&eacute; hay detr&aacute;s y qu&eacute; dejas fuera."),
]

# ---- Step 03 Mood Board assets (shared by both courses) ----
HAVE_ENV_SLIDER=True   # 4 environmental-portraiture examples for the Step 03 vertical slider
ENV_DIR=f"{SITE}/assets/images/important-person/env-examples"
IP_IMG=f"{SITE}/assets/images/important-person"
TPL_DIR=f"{SITE}/assets/templates/important-person"
# Project-folder ZIPs are now split per course AND per language (Chris, 2026-11-22; CLAUDE.md rule 18):
# each holds the mood board PSD + Inspo_Images/ + RAW_Images/ + a READ-ME + the course/language
# PowerPoint presentation template (Step 07). EN zip downloads in #top, ES in #espanol.
MOODBOARD_EXAMPLE=f"{SITE}/assets/images/important-person/mood-board-example-v2.jpg"  # Mr. Silva's finished mood board (David Silva, Father): FULL-WIDTH on the Step 03 "Find Reference Images" card (Chris 2026-10-21: span the page; the float was too small to read the details)
ENV_EXAMPLES=[
 ("env-portrait-metal-worker.jpg","A metalworker in his workshop","Un herrero en su taller"),
 ("env-portrait-butcher.jpg","A butcher in his meat locker","Un carnicero en su c&aacute;mara fr&iacute;a"),
 ("env-portrait-musician.jpg","A musician in his art-filled room","Un m&uacute;sico en su cuarto lleno de arte"),
 ("env-portrait-football.jpg","A football player on the field at night","Un jugador de f&uacute;tbol americano en el campo de noche"),
]

def env_slider(es):
    # HORIZONTAL slider: ONE large landscape image per view (flex:0 0 100%), scroll/snap to the next.
    # Image capped at ~1100px and centered so it showcases big without upscaling the 1000px source much.
    hint = "Despl&aacute;zate de lado para ver los cuatro ejemplos." if es else "Scroll sideways to see all four examples."
    hintline=f'<div style="font-size:11pt;color:#80e0e0;margin-bottom:8px;opacity:0.85;">&#8594; {hint}</div>'
    cards=""
    for slug,en_lab,es_lab in ENV_EXAMPLES:
        lab = es_lab if es else en_lab
        alt = (f"Retrato ambiental: {es_lab}" if es else f"Environmental portrait: {en_lab}")
        cards += ('<div style="flex:0 0 100%;box-sizing:border-box;scroll-snap-align:center;padding:0 4px;">'
                  + '<div style="max-width:1100px;margin:0 auto;">' + framed(f"{ENV_DIR}/{slug}", alt)
                  + f'<div style="font-size:12pt;color:#80e0e0;text-align:center;margin-top:8px;opacity:0.9;line-height:1.4;">{lab}</div></div></div>')
    scroll=('<div class="silva-scroll" style="display:flex;flex-wrap:nowrap;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;'
      'padding:14px 8px 18px;margin:4px 0 2px;border:1px solid rgba(0,184,184,0.30);'
      'background:linear-gradient(90deg, rgba(0,0,0,0.16) 0%, rgba(0,0,0,0.10) 100%);">'
      f'{cards}</div>')
    return hintline+scroll

def project_downloads(es, zip_url):
    # ORANGE Downloads section on the Overview: the per-course, per-language Important_Person
    # project-folder zip (mood board PSD + Inspo_Images + RAW_Images + the PowerPoint template).
    heading="Descarga Tu Carpeta del Proyecto" if es else "Download Your Project Folder"
    if es:
        lead="Descarga la carpeta de tu proyecto. Trae tu plantilla de mood board, dos carpetas (Inspo_Images y RAW_Images) para tus im&aacute;genes, y tu plantilla de presentaci&oacute;n de PowerPoint. La usas durante todo el proyecto."
        label="Carpeta del Proyecto (ZIP)"
        note_t="Despu&eacute;s de que se descargue, descompr&iacute;mela y mueve la carpeta Important_Person a OneDrive &rarr; Carpeta de Fotograf&iacute;a. Esa es tu carpeta para todo este proyecto."
    else:
        lead="Download your project folder. It holds your mood board template, two folders (Inspo_Images and RAW_Images) for your images, and your PowerPoint presentation template. You use it across the whole project."
        label="Important Person Project Folder (ZIP)"
        note_t="After it downloads, unzip it and move the Important_Person folder into OneDrive &rarr; Photography Folder. That is your folder for this whole project."
    return ('<div style="background:linear-gradient(180deg,rgba(255,107,26,0.12) 0%,rgba(255,107,26,0.03) 100%);border:1px solid rgba(255,107,26,0.30);border-left:6px solid #FF6B1A;padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      + section_header(DL_ICON, heading, "#FF6B1A", "#ffb27c")
      + para(lead)
      + '<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:8px;">' + dl_link(zip_url, label, row=True) + '</div>'
      + note_orange(note_t) + '</div>')

def moodboard_downloads(es, zip_url):
    # ORANGE Downloads section repeated on STEP 03 (Chris 2026-10-21): students overlooked the Step 01
    # download and could not find the PSD, so the project folder + a breakdown of its contents + how to
    # open the PSD template live here too, right before they gather images and build.
    if es:
        heading="Descarga la Carpeta del Proyecto"
        already="&iquest;Ya descargaste la carpeta del proyecto en el Paso 01? Entonces usa esa. No necesitas descargarla otra vez."
        lead="Si todav&iacute;a no la descargaste, obtenla con el bot&oacute;n de abajo. La carpeta de tu proyecto tiene todo lo que necesitas para hacer tu mood board. Adentro encontrar&aacute;s:"
        items=[
            ("Carpeta Inspo_Images:","aqu&iacute; guardas las seis im&aacute;genes de ejemplo que encuentras en internet."),
            ("Carpeta RAW_Images:","aqu&iacute; ir&aacute;n tus propias fotos cuando las captures m&aacute;s adelante."),
            ("Important_Person_Mood_Board.psd:","es tu plantilla de mood board. <strong>Haz doble clic en este archivo</strong> para abrirlo en Photoshop y empezar tu tablero."),
            ("Tu plantilla de PowerPoint:","la usar&aacute;s hasta el final, en el Paso 07, para presentar tu ensayo fotogr&aacute;fico."),
        ]
        label="Carpeta del Proyecto (ZIP)"
    else:
        heading="Download the Project Folder"
        already="Already downloaded the project folder on Step 01? Then use that one. You do not need to download it again."
        lead="If you have not downloaded it yet, grab it from the button at the bottom. Your project folder holds everything you need to make your mood board. Inside you will find:"
        items=[
            ("Inspo_Images folder:","this is where you save the six example images you find online."),
            ("RAW_Images folder:","this is where your own photos will go when you capture them later."),
            ("Important_Person_Mood_Board.psd:","this is your mood board template. <strong>Double-click this file</strong> to open it in Photoshop and start your board."),
            ("Your PowerPoint template:","you use it at the very end, in Step 07, to present your photo essay."),
        ]
        label="Important Person Project Folder (ZIP)"
    prominent=('<div style="background:rgba(255,107,26,0.18);border:1px solid rgba(255,107,26,0.45);border-left:5px solid #FF6B1A;padding:14px 18px;margin:2px 0 18px;overflow:hidden;">'
      f'<span style="font-size:13.5pt;color:#ffd9bf;line-height:1.5;"><strong>{already}</strong></span></div>')
    return ('<div style="background:linear-gradient(180deg,rgba(255,107,26,0.12) 0%,rgba(255,107,26,0.03) 100%);border:1px solid rgba(255,107,26,0.30);border-left:6px solid #FF6B1A;padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      + section_header(DL_ICON, heading, "#FF6B1A", "#ffb27c")
      + prominent
      + para(lead)
      + bullets(items, accent="#FF6B1A")
      + '<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:16px;">' + dl_link(zip_url, label, row=True) + '</div>'
      + '</div>')

def pnote(t):
    # PURPLE note, for a callout inside a purple resources_card (keeps the section color cohesive).
    return (f'<div style="background:rgba(139,92,246,0.12);border:1px solid rgba(139,92,246,0.30);border-left:4px solid #8b5cf6;padding:11px 14px;margin:8px 0;overflow:hidden;font-size:12pt;color:rgba(255,255,255,0.90);"><strong>{t}</strong></div>')

def lens_table(es):
    # Canon EOS R50 (RF mount) lens guide for the Step 04 treatment: students pick a lens per image.
    # f-stop (max-aperture) ranges verified from Canon's official spec pages (Chris 2026-10-22, "research
    # the RF lenses"). A real <table> (Canvas keeps tables) inside a .silva-scroll so it scrolls, not
    # breaks, on a phone.
    if es:
        cols=["Lente","Distancia focal","Apertura (n&uacute;mero f)","Mejor para"]
        rows=[
            ("RF-S 10-18mm","ultragran angular","10-18mm","f/4.5-6.3","La vista m&aacute;s amplia, a&uacute;n m&aacute;s que el lente kit. Capta la mayor parte del entorno y el fondo. Ideal para mostrar toda la escena."),
            ("RF-S 18-45mm","lente kit","18-45mm","f/4.5-6.3","Tomas amplias a medias. Cuerpo completo o de la cintura para arriba. Muestra el entorno y el fondo alrededor de tu persona."),
            ("RF 50mm","retrato","50mm","f/1.8","Retratos m&aacute;s cercanos, de la cintura o el pecho para arriba. N&uacute;meros f bajos para un fondo suave y borroso."),
            ("RF-S 55-210mm","telefoto","55-210mm","f/5-7.1","Mucho alcance. &Uacute;salo cuando necesites fotografiar a tu persona desde lejos."),
        ]
    else:
        cols=["Lens","Focal length","Aperture (f-stop)","Best for"]
        rows=[
            ("RF-S 10-18mm","ultra-wide","10-18mm","f/4.5-6.3","The widest view, even wider than the kit lens. Brings in the most environment and background. Great for showing the whole scene."),
            ("RF-S 18-45mm","kit lens","18-45mm","f/4.5-6.3","Wide to medium framing. Full body or waist up. Shows the environment and background around your person."),
            ("RF 50mm","portrait","50mm","f/1.8","Closer portraits, waist up or chest up. Low f-stops for a soft, blurry background."),
            ("RF-S 55-210mm","telephoto","55-210mm","f/5-7.1","Lots of reach. Use it when you need to photograph your person from far away."),
        ]
    th="".join(f'<th style="text-align:left;padding:11px 14px;background:rgba(139,92,246,0.18);border:1px solid rgba(139,92,246,0.35);font-size:10.5pt;letter-spacing:0.06em;text-transform:uppercase;color:#c4b5fd;white-space:nowrap;">{c}</th>' for c in cols)
    trs=""
    for name,role,fl,ap,best in rows:
        trs+=('<tr>'
          f'<td style="padding:11px 14px;border:1px solid rgba(139,92,246,0.22);vertical-align:top;white-space:nowrap;"><span style="font-size:12.5pt;color:#ffffff;"><strong>{name}</strong></span><span style="display:block;font-size:9.5pt;color:#c4b5fd;letter-spacing:0.05em;text-transform:uppercase;margin-top:3px;">{role}</span></td>'
          f'<td style="padding:11px 14px;border:1px solid rgba(139,92,246,0.22);vertical-align:top;font-size:12pt;color:rgba(255,255,255,0.90);white-space:nowrap;">{fl}</td>'
          f'<td style="padding:11px 14px;border:1px solid rgba(139,92,246,0.22);vertical-align:top;font-size:12pt;color:rgba(255,255,255,0.90);white-space:nowrap;">{ap}</td>'
          f'<td style="padding:11px 14px;border:1px solid rgba(139,92,246,0.22);vertical-align:top;font-size:11.5pt;color:rgba(255,255,255,0.90);line-height:1.5;min-width:230px;">{best}</td>'
          '</tr>')
    table=('<table style="width:100%;min-width:620px;border-collapse:collapse;margin:4px 0 2px;">'
      f'<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>')
    return f'<div class="silva-scroll" style="overflow-x:auto;overflow-y:hidden;padding-bottom:8px;">{table}</div>'

def ip_deck_showcase(es, deck_preview, p2):
    # PURPLE Resources card on Step 07: previews the PowerPoint template and lists its pages.
    # Photo 2 adds the "My Lighting & Process" page before the reflection.
    heading="Tu Plantilla de PowerPoint" if es else "Your PowerPoint Template"
    if es:
        lead="Usa esta plantilla de 16:9 como tu punto de partida. Tiene todo lo que necesitas:"
        items=[
            ("P&aacute;gina de portada:","una foto de tu persona importante, un autorretrato tuyo, y tu nombre, periodo y curso."),
            ("P&aacute;gina de retrato ambiental:","tu Imagen 1, tu persona en su propio espacio."),
            ("Dos p&aacute;ginas de apoyo:","tu Imagen 2 e Imagen 3, tu persona en acci&oacute;n."),
        ]
        if p2:
            items.append(("P&aacute;gina de Iluminaci&oacute;n y Proceso:","c&oacute;mo iluminaste y diste forma a la luz en cada imagen. Esta p&aacute;gina es tu nivel de Fotograf&iacute;a 2."))
        items.append(("P&aacute;gina de reflexi&oacute;n:","la p&aacute;gina final, donde dices qui&eacute;n es tu persona y por qu&eacute; la elegiste."))
        inside="La plantilla ya est&aacute; dentro de la carpeta del proyecto que descargaste en el Resumen."
        cap=("Las seis p&aacute;ginas: portada, retrato ambiental, dos im&aacute;genes de apoyo, tu p&aacute;gina de iluminaci&oacute;n y la reflexi&oacute;n." if p2
             else "Las cinco p&aacute;ginas: portada, retrato ambiental, dos im&aacute;genes de apoyo y la reflexi&oacute;n.")
    else:
        lead="Use this 16:9 template as your starting point. It has everything you need:"
        items=[
            ("Cover page:","a photo of your important person, a self-portrait of you, and your name, period, and course."),
            ("Environmental portrait page:","your Image 1, your person in their own space."),
            ("Two supporting image pages:","your Image 2 and Image 3, your person in action."),
        ]
        if p2:
            items.append(("My Lighting &amp; Process page:","how you lit and shaped the light on each image. This page is your Photography 2 level."))
        items.append(("Reflection page:","the closing page, where you say who your person is and why you chose them."))
        inside="The template is already inside the project folder you downloaded on the Overview."
        cap=("All six pages: cover, environmental portrait, two supporting images, your lighting page, and the reflection." if p2
             else "All five pages: cover, environmental portrait, two supporting images, and the reflection.")
    alt=("Un vistazo de la plantilla de PowerPoint de la Persona Importante" if es
         else "A preview of the Important Person PowerPoint template: cover, the photo essay pages, and the reflection")
    inner=(para(lead)+bullets(items,accent="#8b5cf6")
      + (framed(deck_preview, alt)
         + f'<div style="font-size:11pt;color:#80e0e0;text-align:center;margin-top:8px;opacity:0.9;line-height:1.45;">{cap}</div>' if HAVE_DECK_PREVIEW else "")
      + para(inside))
    return resources_card(heading, inner, es)

def build(course):
    p2 = (course == "photo2")
    PROJNUM = "01"  # Important Person is each course's FIRST project (a project, not a module)
    CL_EN = "Photography 2A" if p2 else "Photography 1A"
    IMGDIR=f"{SITE}/assets/images/{course}/important-person"
    HEADER=f"{IMGDIR}/header-v1.jpg"
    S2_FLOAT=f"{IMGDIR}/journal-float-v1.jpg"
    S3_FLOAT=f"{IMGDIR}/storyboard-float-v1.jpg"
    OVER=f"{course}-important-person-overview.html"
    S2=f"{course}-important-person-step02-choose-your-person.html"
    S3=f"{course}-important-person-step03-mood-board.html"
    S4=f"{course}-important-person-step04-storyboard.html"
    S5=f"{course}-important-person-step05-capture-contact.html"
    S6=f"{course}-important-person-step06-cull-edit.html"
    S7=f"{course}-important-person-step07-present-reflect.html"
    S5_FLOAT=f"{IMGDIR}/capture-float-v1.jpg"
    S6_FLOAT=f"{IMGDIR}/cull-float-v1.jpg"
    S7_FLOAT=f"{IMGDIR}/present-float-v1.jpg"
    CL_SHORT="Photo 2" if p2 else "Photo 1"
    cnum = "2" if p2 else "1"
    ZIP_EN=f"{TPL_DIR}/Important-Person-Photo-{cnum}-Project-Folder-EN.zip"
    ZIP_ES=f"{TPL_DIR}/Important-Person-Photo-{cnum}-Project-Folder-ES.zip"
    DECK_PREVIEW=f"{IP_IMG}/deck-preview-{course}-v1.jpg"

    def nav(current,dots,stepnav):
        return ('      <div class="silva-breadcrumb">\n'
                '        <a href="/curriculum.html">Curriculum Catalog</a>\n'
                '        <span class="bc-sep">&rsaquo;</span>\n'
                f'        <a href="{OVER}" class="bc-hide-sm">Important Person</a>\n'
                '        <span class="bc-sep bc-hide-sm">&rsaquo;</span>\n'
                f'        <span class="bc-current">{current}</span>\n'
                '      </div>\n'
                '      <div class="silva-nav-spacer"></div>\n'
                f'      <div class="silva-dots" aria-label="Module progress">{dots}</div>\n'
                f'      <div class="silva-step-nav">{stepnav}</div>')
    HREFS=[OVER,S2,S3,S4,S5,S6,S7]; TITLES=[("1","Step 01"),("2","Step 02"),("3","Step 03"),("4","Step 04"),("5","Step 05"),("6","Step 06"),("7","Step 07")]
    def dots_for(ai):
        return "".join(dot("" if i==ai else HREFS[i], lab, title, i==ai, module=False) for i,(lab,title) in enumerate(TITLES))

    # ================= OVERVIEW (Step 01) =================
    def overview():
        en=banner(f"Project {PROJNUM} &bull; Step 01","The Important Person Project",
            "A three photo essay to honor someone who makes your life better. Read this page, then go to Step 02.",
            "#espanol","Clic para Espa&ntilde;ol", HICON_CAMERA_KIT)
        en+=type_card("overview","Step 01 &middot; Overview","Honor Someone, in Three Photos",
            para("In this project you <strong>honor</strong> one important person in your life with a <strong>three image photo essay</strong>. Pick someone who is part of your life <strong>right now</strong> and still makes it better today. It could be a parent, an aunt, an uncle, a grandparent, a coach, a teacher, a mentor, or a close friend.")
            + para("This is more than three photos. It is a true story, told in images, meant to <strong>move the people who see it</strong> and make them feel why this person matters to you. All three photos are captured in <strong>horizontal (landscape) orientation</strong>, and they work together as one story:")
            + bullets([
                ("Image 1 &middot; Environmental portrait:","your person in their own space, surrounded by the things that show who they are. Waist up, and they can look at the camera or be caught in a real moment."),
                ("Image 2 &middot; Close action:","a medium to close photo of your person in action, doing their thing, framed tight so we feel the intensity."),
                ("Image 3 &middot; Wide action:","a wider photo, framed from the knees up to full body, that shows the whole scene and the bigger moment."),
            ])
            + note("All three photos are horizontal. Together they move from who your person is, to them in action up close, to the full scene.")
            + (framed(HEADER,"Mr. Silva with Mr. Garcia, the teacher who was there for him during a hard time in his childhood") + '<div style="font-size:11pt;color:#80e0e0;text-align:center;margin-top:8px;opacity:0.9;line-height:1.45;">Mr. Silva with Mr. Garcia at a celebration dinner, fall 2021. The teacher he would have honored with this project back in high school. Read the note below.</div>' if HAVE_HEADER else ""))
        en+=card("ENVIRONMENTAL PORTRAITURE","See What an Environmental Portrait Looks Like",
            para("Your Image 1 is an <strong>environmental portrait</strong>: your person in their own world, surrounded by the things that show who they are. Here are four examples. Study how each one tells you who the person is before they say a word.")
            + (env_slider(False) if HAVE_ENV_SLIDER else ""))
        en+=card("A NOTE FROM MR. SILVA","Who I Would Have Chosen",
            para("If I had done this project back in high school, I would have chosen <strong>Mr. Garcia</strong>. He was my teacher, and he was there for me through a hard, tumultuous time in my childhood. He still mentors me today, but the moment to tell this story was back then, when he was actively my teacher and in my corner every day. That is exactly why you choose someone who is in your life and holding you up <strong>right now</strong>.")
            + note("Your three images will be all new: thoughtful, creative, and intentional photos you plan and capture with the school camera kit, made just for this project. Every image is new work, not old pictures pulled from your camera roll."))
        en+=project_downloads(False, ZIP_EN)
        en+=card("WORK LIKE A PHOTOJOURNALIST","Tell the Truth With Your Camera",
            para("A <strong>photojournalist</strong> tells a true story with honest photos. They do not fake it. They capture real moments as they happen, and that is what makes the photos powerful.")
            + para("Do the same here. Show your person as they really are, doing what they really do. The most moving image is almost always the most honest one."))
        en+=standards_box(False, STANDARDS)
        en+=card("WHY THIS PERSON","Start With Someone Who Matters",
            para("The strongest photo stories come from real feelings. Think about someone who makes your life better. Maybe they teach you something, believe in you, work hard for you, or show you how to do something you love.")
            + note("<strong>Choose someone who is in your life right now.</strong> They must still be actively helping, teaching, or inspiring you today, in the present. You can write about what they have done for you in the past, but they need to be a positive part of your life now. This is not a look back at someone from your past.")
            + para("The more the person means to you, the stronger your photos will be. You will get to know their story and show it through your three images."))
        en+=card("AN EXAMPLE SERIES","A Coach, Told in Three Photos",
            para("Here is what a finished series could look like. Picture an important person who is a football coach.")
            + bullets([
                ("Image 1 &middot; Environmental portrait:","the coach in the locker room after hours, fastening a facemask onto a helmet. He is surrounded by gear, still in his team polo with a whistle around his neck, lit by moody low light. Waist up and horizontal. We learn who he is before he says a word."),
                ("Image 2 &middot; Close action:","the coach grabbing a player by the facemask, firing him up, telling him he can do it. Framed close and full of intensity. We see what he does."),
                ("Image 3 &middot; Wide action:","the whole team celebrating the win, the coach lifting his arm in the middle of it. A wide photo, knees to full body. We feel the big moment."),
            ])
            + note("Your person does not have to be a coach. A cook in their kitchen, a mechanic in the shop, an abuela at the stove, a musician on a stage, anyone with a space and a craft works. Pick someone you can be with while they do their thing, then plan your own three photos the same way: who they are, them in action up close, then the wide moment."))
        en+=card("HOW THIS PROJECT WORKS","From an Idea to a Photo Story",
            para("You are on Step 01 now: read this page so you understand the project. Here are all seven steps, start to finish.")
            + bullets([
                ("Step 02 &middot; Choose Your Person:","in your journal, brainstorm three important people, with why you are considering each one and how they impacted your life, then pick the one with the strongest story."),
                ("Step 03 &middot; Mood Board:","pick your person, find six example photos online that show the look you want, then design your mood board."),
                ("Step 04 &middot; Storyboard &amp; Treatment:","plan your three images on paper. Sketch each one and write its full plan: composition, focal length, aperture, and lighting."),
                ("Step 05 &middot; Capture &amp; Contact:","photograph your series with the school camera kit, offload your full take, and build a 12-up contact sheet."),
                ("Step 06 &middot; Cull &amp; Edit:","select your three strongest images, give them a clean edit, and turn in a 6-up contact sheet with your final three."),
                ("Step 07 &middot; Present &amp; Reflect:","build your PowerPoint, present your photo essay to the class, and finish with your reflection on the closing page."),
            ]))
        en+=resources_card("Key Words",
            vocab_grid("On the Quiz",
              "Heads up: these key words will show up on your quizzes, the mid-semester quiz and the end-of-semester quiz before finals. Learn them now, not the night before.",
              VOCAB_EN), False)
        en+=next_up("UP NEXT &middot; STEP 02 - Choose Your Person","Open your journal and brainstorm three people you could tell a story about.")

        es=banner(f"Proyecto {PROJNUM} &bull; Paso 01","El Proyecto de la Persona Importante",
            "Un ensayo fotogr&aacute;fico de tres im&aacute;genes para honrar a alguien que hace tu vida mejor. Lee esta p&aacute;gina y luego ve al Paso 02.",
            "#top","Back to English", HICON_CAMERA_KIT)
        es+=type_card("overview","Paso 01 &middot; Resumen","Honra a Alguien, en Tres Fotos",
            para("En este proyecto <strong>honras</strong> a una persona importante en tu vida con un <strong>ensayo fotogr&aacute;fico de tres im&aacute;genes</strong>. Elige a alguien que sea parte de tu vida <strong>ahora mismo</strong> y que todav&iacute;a la haga mejor hoy. Puede ser un pap&aacute;, una mam&aacute;, una t&iacute;a, un t&iacute;o, un abuelo, un entrenador, un maestro, un mentor o un buen amigo.")
            + para("Esto es m&aacute;s que tres fotos. Es una historia verdadera, contada en im&aacute;genes, hecha para <strong>conmover a quien la ve</strong> y hacer que sienta por qu&eacute; esta persona es importante para ti. Las tres fotos se capturan en <strong>orientaci&oacute;n horizontal</strong> y trabajan juntas como una sola historia:")
            + bullets([
                ("Imagen 1 &middot; Retrato ambiental:","tu persona en su propio espacio, rodeada de las cosas que muestran qui&eacute;n es. De la cintura para arriba, y puede mirar a la c&aacute;mara o estar en un momento real."),
                ("Imagen 2 &middot; Acci&oacute;n cercana:","una foto media a cercana de tu persona en acci&oacute;n, haciendo lo suyo, encuadrada de cerca para sentir la intensidad."),
                ("Imagen 3 &middot; Acci&oacute;n abierta:","una foto m&aacute;s abierta, encuadrada de las rodillas hasta el cuerpo completo, que muestra toda la escena y el momento m&aacute;s grande."),
            ])
            + note("Las tres fotos son horizontales. Juntas van de qui&eacute;n es tu persona, a ella en acci&oacute;n de cerca, hasta la escena completa.")
            + (framed(HEADER,"El Sr. Silva con el Sr. Garcia, el maestro que estuvo con &eacute;l durante una &eacute;poca dif&iacute;cil de su ni&ntilde;ez") + '<div style="font-size:11pt;color:#80e0e0;text-align:center;margin-top:8px;opacity:0.9;line-height:1.45;">El Sr. Silva con el Sr. Garcia en una cena de celebraci&oacute;n, oto&ntilde;o de 2021. El maestro que habr&iacute;a honrado con este proyecto cuando estaba en la prepa. Lee la nota abajo.</div>' if HAVE_HEADER else ""))
        es+=card("RETRATO AMBIENTAL","Mira C&oacute;mo se Ve un Retrato Ambiental",
            para("Tu Imagen 1 es un <strong>retrato ambiental</strong>: tu persona en su propio mundo, rodeada de las cosas que muestran qui&eacute;n es. Aqu&iacute; hay cuatro ejemplos. Observa c&oacute;mo cada uno te dice qui&eacute;n es la persona antes de que diga una palabra.")
            + (env_slider(True) if HAVE_ENV_SLIDER else ""))
        es+=card("UNA NOTA DEL SR. SILVA","A Qui&eacute;n Habr&iacute;a Elegido Yo",
            para("Si hubiera hecho este proyecto en la prepa, habr&iacute;a elegido al <strong>Sr. Garcia</strong>. Fue mi maestro, y estuvo conmigo durante una &eacute;poca dif&iacute;cil y dolorosa de mi ni&ntilde;ez. Todav&iacute;a es mi mentor hoy, pero el momento de contar esta historia era entonces, cuando era activamente mi maestro y estaba conmigo cada d&iacute;a. Por eso eliges a alguien que est&eacute; en tu vida y te sostenga <strong>ahora mismo</strong>.")
            + note("Tus tres im&aacute;genes ser&aacute;n todas nuevas: fotos pensadas, creativas e intencionales que planeas y capturas con el kit de c&aacute;mara de la escuela, hechas solo para este proyecto. Cada imagen es trabajo nuevo, no fotos viejas sacadas de tu galer&iacute;a."))
        es+=project_downloads(True, ZIP_ES)
        es+=card("TRABAJA COMO FOTOPERIODISTA","Di la Verdad con Tu C&aacute;mara",
            para("Un <strong>fotoperiodista</strong> cuenta una historia verdadera con fotos honestas. No finge. Captura momentos reales tal como pasan, y eso es lo que hace poderosas a las fotos.")
            + para("Haz lo mismo aqu&iacute;. Muestra a tu persona tal como es, haciendo lo que de verdad hace. La imagen que m&aacute;s conmueve casi siempre es la m&aacute;s honesta."))
        es+=standards_box(True, STANDARDS)
        es+=card("POR QU&Eacute; ESTA PERSONA","Empieza con Alguien que Importa",
            para("Las historias en fotos m&aacute;s fuertes nacen de sentimientos reales. Piensa en alguien que hace tu vida mejor. Tal vez te ense&ntilde;a algo, cree en ti, trabaja duro por ti o te muestra c&oacute;mo hacer algo que amas.")
            + note("<strong>Elige a alguien que est&eacute; en tu vida ahora mismo.</strong> Debe seguir ayud&aacute;ndote, ense&ntilde;&aacute;ndote o inspir&aacute;ndote hoy, en el presente. Puedes escribir sobre lo que ha hecho por ti en el pasado, pero debe ser una parte positiva de tu vida ahora. Este no es un recuerdo de alguien de tu pasado.")
            + para("Entre m&aacute;s signifique la persona para ti, m&aacute;s fuertes ser&aacute;n tus fotos. Conocer&aacute;s su historia y la mostrar&aacute;s con tus tres im&aacute;genes."))
        es+=card("UNA SERIE DE EJEMPLO","Un Entrenador, Contado en Tres Fotos",
            para("As&iacute; podr&iacute;a verse una serie terminada. Imagina que tu persona importante es un entrenador de f&uacute;tbol americano.")
            + bullets([
                ("Imagen 1 &middot; Retrato ambiental:","el entrenador en el vestidor despu&eacute;s de clases, ajustando la careta a un casco. Est&aacute; rodeado de equipo, todav&iacute;a con su polo del equipo y un silbato al cuello, con luz baja y de ambiente. De la cintura para arriba y horizontal. Sabemos qui&eacute;n es antes de que diga una palabra."),
                ("Imagen 2 &middot; Acci&oacute;n cercana:","el entrenador agarrando a un jugador por la careta, d&aacute;ndole &aacute;nimo, dici&eacute;ndole que s&iacute; puede. Encuadrada de cerca y llena de intensidad. Vemos lo que hace."),
                ("Imagen 3 &middot; Acci&oacute;n abierta:","todo el equipo celebrando la victoria, con el entrenador levantando el brazo en medio de todos. Una foto abierta, de las rodillas al cuerpo completo. Sentimos el gran momento."),
            ])
            + note("Tu persona no tiene que ser un entrenador. Un cocinero en su cocina, un mec&aacute;nico en el taller, una abuela en la estufa, un m&uacute;sico en un escenario, cualquiera con un espacio y un oficio sirve. Elige a alguien con quien puedas estar mientras hace lo suyo, y luego planea tus propias tres fotos igual: qui&eacute;n es, en acci&oacute;n de cerca, y luego el momento abierto."))
        es+=card("C&Oacute;MO FUNCIONA ESTE PROYECTO","De una Idea a una Historia en Fotos",
            para("Est&aacute;s en el Paso 01 ahora: lee esta p&aacute;gina para entender el proyecto. Aqu&iacute; est&aacute;n los siete pasos, de principio a fin.")
            + bullets([
                ("Paso 02 &middot; Elige a Tu Persona:","en tu diario, haz una lluvia de ideas de tres personas importantes, con por qu&eacute; consideras a cada una y c&oacute;mo impactaron tu vida, luego elige la de la historia m&aacute;s fuerte."),
                ("Paso 03 &middot; Mood Board:","elige a tu persona, busca seis fotos de ejemplo en internet que muestren el estilo que quieres y dise&ntilde;a tu mood board."),
                ("Paso 04 &middot; Storyboard y Tratamiento:","planea tus tres im&aacute;genes en papel. Dibuja cada una y escribe su plan completo: composici&oacute;n, distancia focal, apertura e iluminaci&oacute;n."),
                ("Paso 05 &middot; Captura y Contacto:","fotograf&iacute;a tu serie con el kit de c&aacute;mara de la escuela, descarga tu toma completa y arma una hoja de contactos de 12."),
                ("Paso 06 &middot; Selecciona y Edita:","elige tus tres im&aacute;genes m&aacute;s fuertes, dales una edici&oacute;n limpia y entrega una hoja de contactos de 6 con tus tres finales."),
                ("Paso 07 &middot; Presenta y Reflexiona:","arma tu PowerPoint, presenta tu ensayo fotogr&aacute;fico a la clase y termina con tu reflexi&oacute;n en la p&aacute;gina final."),
            ]))
        es+=resources_card("Palabras Clave",
            vocab_grid("En el Examen",
              "Atenci&oacute;n: estas palabras clave aparecer&aacute;n en tus ex&aacute;menes, el examen de mitad de semestre y el de fin de semestre antes de los finales. Apr&eacute;ndelas ahora, no la noche anterior.",
              VOCAB_ES), True)
        es+=next_up("A CONTINUACI&Oacute;N &middot; PASO 02 - Elige a Tu Persona","Abre tu diario y haz una lluvia de ideas de tres personas sobre las que podr&iacute;as contar una historia.")

        stepnav=f'<a href="{S2}" class="silva-step-btn">Step 02 &#8594;</a>'
        bottom=f'<div class="silva-bottom-nav"><span></span><a href="{S2}" class="silva-bottom-btn">Next: Step 02 &#8594;</a></div>'
        return wrap_page(f"The Important Person Project | {CL_EN} | PVHS", nav("Step 01",dots_for(0),stepnav), top_wrap(en,es), bottom)

    # ================= STEP 02: Choose Your Person (journal writing exercise) =================
    def step02():
        en=banner(f"Project {PROJNUM} &bull; Step 02","Choose Your Important Person",
            "A journal writing exercise. Brainstorm three people you could honor, then pick the one with the strongest story.",
            "#espanol","Clic para Espa&ntilde;ol", HICON_SKETCH)
        en+=card("STEP 02 &middot; JOURNAL / BRAINSTORM","Write About Three People You Could Choose",
            (float_right(S2_FLOAT,"Mr. Garcia in 1996, a black and white portrait with his Hasselblad 500C medium format camera on a tripod","Mr. Garcia in 1996, with his own Hasselblad 500C. Mr. Silva&rsquo;s example (see the overview); your important person is someone active in your life now.") if HAVE_S2_FLOAT else "")
            + para("Before you pick up a camera, think on paper. In your journal, brainstorm <strong>three different people</strong> you could tell a story about. Writing it out helps you choose the person with the strongest story.")
            + note("Each person on your list must be in your life <strong>right now</strong> and still helping, teaching, or inspiring you today. You can mention the past, but they have to be a positive part of your life in the present, not someone only from your past.")
            + para("For each of your three people, write <strong>why you are considering them</strong> and <strong>how they have impacted your life</strong>. A few honest sentences for each.")
            + bullets([
                ("Person 1:","their name and how you know them, why you are considering them, and how they have impacted your life."),
                ("Person 2:","their name and how you know them, why you are considering them, and how they have impacted your life."),
                ("Person 3:","their name and how you know them, why you are considering them, and how they have impacted your life."),
            ])
            + para("Stuck? Answer questions like these in your own words: What has this person done for you? What do they do that you admire? How did they change your life or help you grow? What would you want other people to see about them?")
            + note("Write in full sentences, in your own words. There are no wrong answers here. This is your thinking on paper."))
        en+=deliverables_box(False,
            [("1 journal photo (JPG):","a clear photo of your journal page showing your three people, why you are considering each one, and how they impacted your life, uploaded to this Canvas assignment.")])
        en+=card("HOW TO TURN IT IN","Scan Your Journal Page With Your iPad",
            para("Your brainstorm is on paper, so you will take a photo of it to turn it in. Use your <strong>school student iPad</strong> as a camera. This is how we scan paper work in this class.")
            + bullets([
                ("Lay your journal flat:","open to your brainstorm page in good light, with no shadow across it."),
                ("Take a photo with your student iPad:","fill the frame with your page and keep it straight, so your writing is easy to read."),
                ("Upload the JPG:","upload your photo to this Canvas assignment."),
            ]))
        en+=next_up("UP NEXT &middot; STEP 03 - Build Your Mood Board","Research reference images for your three people, then design a mood board for the one you choose.")

        es=banner(f"Proyecto {PROJNUM} &bull; Paso 02","Elige a Tu Persona Importante",
            "Un ejercicio de escritura en el diario. Haz una lluvia de ideas de tres personas que podr&iacute;as honrar y elige la de la historia m&aacute;s fuerte.",
            "#top","Back to English", HICON_SKETCH)
        es+=card("PASO 02 &middot; DIARIO / LLUVIA DE IDEAS","Escribe Sobre Tres Personas que Podr&iacute;as Elegir",
            (float_right(S2_FLOAT,"El Sr. Garcia en 1996, un retrato en blanco y negro con su c&aacute;mara Hasselblad 500C de formato medio sobre un tr&iacute;pode","El Sr. Garcia en 1996, con su propia Hasselblad 500C. El ejemplo del Sr. Silva (ver el resumen); tu persona importante es alguien activo en tu vida ahora.") if HAVE_S2_FLOAT else "")
            + para("Antes de tomar una c&aacute;mara, piensa en papel. En tu diario, haz una lluvia de ideas de <strong>tres personas distintas</strong> sobre las que podr&iacute;as contar una historia. Escribirlo te ayuda a elegir a la persona de la historia m&aacute;s fuerte.")
            + note("Cada persona de tu lista debe estar en tu vida <strong>ahora mismo</strong> y seguir ayud&aacute;ndote, ense&ntilde;&aacute;ndote o inspir&aacute;ndote hoy. Puedes mencionar el pasado, pero debe ser una parte positiva de tu vida en el presente, no alguien solo de tu pasado.")
            + para("Para cada una de tus tres personas, escribe <strong>por qu&eacute; la est&aacute;s considerando</strong> y <strong>c&oacute;mo ha impactado tu vida</strong>. Unas cuantas oraciones honestas para cada una.")
            + bullets([
                ("Persona 1:","su nombre y c&oacute;mo la conoces, por qu&eacute; la est&aacute;s considerando y c&oacute;mo ha impactado tu vida."),
                ("Persona 2:","su nombre y c&oacute;mo la conoces, por qu&eacute; la est&aacute;s considerando y c&oacute;mo ha impactado tu vida."),
                ("Persona 3:","su nombre y c&oacute;mo la conoces, por qu&eacute; la est&aacute;s considerando y c&oacute;mo ha impactado tu vida."),
            ])
            + para("&iquest;No sabes qu&eacute; escribir? Contesta preguntas como estas con tus propias palabras: &iquest;Qu&eacute; ha hecho esta persona por ti? &iquest;Qu&eacute; hace que admiras? &iquest;C&oacute;mo cambi&oacute; tu vida o te ayud&oacute; a crecer? &iquest;Qu&eacute; te gustar&iacute;a que otras personas vieran de ella?")
            + note("Escribe en oraciones completas, con tus propias palabras. Aqu&iacute; no hay respuestas incorrectas. Este es tu pensamiento en papel."))
        es+=deliverables_box(True,
            [("1 foto del diario (JPG):","una foto clara de tu p&aacute;gina del diario que muestre tus tres personas, por qu&eacute; consideras a cada una y c&oacute;mo impactaron tu vida, subida a esta tarea de Canvas.")])
        es+=card("C&Oacute;MO ENTREGARLO","Escanea Tu P&aacute;gina del Diario con Tu iPad",
            para("Tu lluvia de ideas est&aacute; en papel, as&iacute; que tomar&aacute;s una foto de ella para entregarla. Usa tu <strong>iPad escolar de estudiante</strong> como c&aacute;mara. As&iacute; escaneamos el trabajo en papel en esta clase.")
            + bullets([
                ("Pon tu diario plano:","&aacute;brelo en tu p&aacute;gina de ideas con buena luz, sin que una sombra la cruce."),
                ("Toma una foto con tu iPad de estudiante:","llena el encuadre con tu p&aacute;gina y mantenla derecha, para que tu letra se lea f&aacute;cil."),
                ("Sube el JPG:","sube tu foto a esta tarea de Canvas."),
            ]))
        es+=next_up("A CONTINUACI&Oacute;N &middot; PASO 03 - Crea Tu Mood Board","Investiga im&aacute;genes de referencia para tus tres personas, luego dise&ntilde;a un mood board para la que elijas.")

        stepnav=f'<a href="{OVER}" class="silva-step-btn">&#8592; Step 01</a> <a href="{S3}" class="silva-step-btn">Step 03 &#8594;</a>'
        bottom=f'<div class="silva-bottom-nav"><a href="{OVER}" class="silva-bottom-btn">&#8592; Step 01</a><a href="{S3}" class="silva-bottom-btn">Step 03 &#8594;</a></div>'
        return wrap_page(f"Step 2: Choose Your Person | The Important Person Project | {CL_EN} | PVHS", nav("Step 02",dots_for(1),stepnav), top_wrap(en,es), bottom)

    # ================= STEP 03: Mood Board (research + design, Photoshop) =================
    def step03():
        en=banner(f"Project {PROJNUM} &bull; Step 03","Build Your Mood Board",
            "Research the photos you want to make, then design a mood board for the person you choose.",
            "#espanol","Clic para Espa&ntilde;ol", HICON_DESIGN)
        en+=card("STEP 03 &middot; GATHER YOUR VISION","What a Mood Board Is",
            para("A <strong>mood board</strong> is a collage of <strong>example photos</strong> that shows the look and feeling you are going for, before you ever pick up a camera. Photographers, designers, and filmmakers all build one. You <strong>search the internet</strong> for example photos that match the kind of images you want to make, then arrange them into one board. It becomes your <strong>visual roadmap</strong> for the three photos you will capture later.")
            + note("<strong>These are NOT photos of your important person, and NOT from your camera roll.</strong> They are example images you find <strong>online</strong> that show the style, setting, and feeling you want. You will capture your own real photos of your person later with the school camera kit."))
        if p2:
            en+=card("YOUR LIGHTING &middot; REQUIRED","You Light Every Image With Off-Camera Flash",
                para("In Photography 2, you <strong>light all three images with off-camera flash</strong>. You will use our <strong>Godox AD200 Pro II</strong> on a light stand with a modifier, placed off to the side to shape the light the way you want. This is required for every photo.")
                + para("So your research and your mood board should show the <strong>lighting look</strong> you are going for: light that is placed intentionally and shaped, not just whatever light is already there. Look for reference images with strong, directional, off-camera light.")
                + note("Photographing outdoors in bright sun? You may also need <strong>ND filters</strong> to control the exposure, and a <strong>scrim</strong> with an assistant, a classmate or a family member, to soften or block the sun. Plan for that in your mood board."))
        else:
            en+=card("YOUR LIGHTING","Work With the Light You Have",
                para("In Photography 1, you are <strong>not required</strong> to use off-camera flash, strobes, or modifiers. Work with the natural light in your person&rsquo;s space. Real, honest light is part of telling a true story.")
                + para("If you want to push for higher-quality images, <strong>reflectors and scrims</strong> are available to bounce light into shadows or soften harsh sun. Use them if they help your photo, they are optional for you. Let your research and mood board show the light you can actually work with."))
        en+=moodboard_downloads(False, ZIP_EN)
        en+=card("FIND EXAMPLE IMAGES / COLLECT YOUR INSPO","Find Example Images Online",
            para("In Step 02 you brainstormed three people. Now <strong>pick the one</strong> with the strongest story, the person you will actually photograph, and focus on them. Then <strong>search the internet</strong> for <strong>six example photos</strong> that match the kind of images you want to make for your three photo series, two options for each of your three photos:")
            + bullets([
                ("2 for the environmental portrait:","two online examples of a person in their own space, the way your Image 1 will look."),
                ("2 for the closer supporting image:","two online examples of a closer, tight photo of someone in action, like your Image 2."),
                ("2 for the wider supporting image:","two online examples of a wider photo of the action or the scene, like your Image 3."),
            ])
            + para("That is <strong>six example photos</strong> in all, two options for each of your three photos, so you can choose the strongest idea for each one. Save them into the <strong>Inspo_Images</strong> folder inside the Important_Person project folder you downloaded above.")
            + note("<strong>You are not searching your camera roll, and these are not photos of your person.</strong> You are searching <strong>online</strong> for example images that show the look you want, so you have a clear plan before you capture your own photos later.")
            + framed(MOODBOARD_EXAMPLE,"Mr. Silva&rsquo;s finished mood board honoring his father, David Silva, with two options for each of the three photos")
            + '<div style="font-size:11pt;color:#80e0e0;text-align:center;margin-top:8px;opacity:0.9;line-height:1.45;">Mr. Silva&rsquo;s finished mood board for his father, David Silva: two options each for the environmental portrait and the two supporting images.</div>')
        en+=deliverables_box(False,
            [("1 mood board (JPG):","your finished mood board for the person you chose, with their name in the bottom right, exported as a JPG and uploaded to this Canvas assignment.")])
        en+=card("BUILD IT IN PHOTOSHOP","Make Your Mood Board",
            para("You have your person and your six reference images. Now build your mood board. <strong>Talk to Mr. Silva about who you chose.</strong> He will come around next week to see your person and your inspiration images, so he knows who you picked and what you plan to capture.")
            + bullets([
                ("Open the template:","in the project folder you downloaded above, <strong>double-click Important_Person_Mood_Board.psd</strong> to open it in Photoshop."),
                ("Place your images:","go to <strong>File &gt; Place Embedded</strong> and add your six reference images, two for each of your three planned photos. Arrange them to fill the board, like Mr. Silva&rsquo;s example above."),
                ("Add the name:","in the <strong>Name:</strong> field at the bottom right, type your important person&rsquo;s name."),
                ("Save a copy as JPG:","go to <strong>File &gt; Save a Copy</strong>, change the format to <strong>JPG</strong>, and save it in your project folder."),
                ("Upload the JPG:","upload your mood board JPG to this Canvas assignment."),
            ]))
        en+=next_up("UP NEXT &middot; STEP 04 - Storyboard &amp; Treatment","With your person chosen and your vision set, plan your three images on paper: sketch each one and write its full plan.")

        es=banner(f"Proyecto {PROJNUM} &bull; Paso 03","Crea Tu Mood Board",
            "Investiga las fotos que quieres hacer, luego dise&ntilde;a un mood board para la persona que elijas.",
            "#top","Back to English", HICON_DESIGN)
        es+=card("PASO 03 &middot; RE&Uacute;NE TU VISI&Oacute;N","Qu&eacute; Es un Mood Board",
            para("Un <strong>mood board</strong> es un collage de <strong>fotos de ejemplo</strong> que muestra el estilo y el sentimiento que buscas, antes de tomar una c&aacute;mara. Los fot&oacute;grafos, dise&ntilde;adores y cineastas lo usan. <strong>Buscas en internet</strong> fotos de ejemplo que se parezcan al tipo de im&aacute;genes que quieres hacer, y las acomodas en un tablero. Se convierte en tu <strong>mapa visual</strong> para las tres fotos que capturar&aacute;s despu&eacute;s.")
            + note("<strong>Estas NO son fotos de tu persona importante, ni de la galer&iacute;a de tu tel&eacute;fono.</strong> Son im&aacute;genes de ejemplo que encuentras <strong>en internet</strong> y que muestran el estilo, el lugar y el sentimiento que buscas. T&uacute; capturar&aacute;s tus propias fotos reales de tu persona despu&eacute;s con el kit de c&aacute;mara de la escuela."))
        if p2:
            es+=card("TU ILUMINACI&Oacute;N &middot; OBLIGATORIA","Iluminas Cada Imagen con Flash Fuera de C&aacute;mara",
                para("En Fotograf&iacute;a 2, <strong>iluminas las tres im&aacute;genes con flash fuera de c&aacute;mara</strong>. Usar&aacute;s nuestro <strong>Godox AD200 Pro II</strong> en un tr&iacute;pode de luz con un modificador, colocado a un lado para dar forma a la luz como t&uacute; quieras. Es obligatorio para cada foto.")
                + para("Por eso tu investigaci&oacute;n y tu mood board deben mostrar el <strong>estilo de luz</strong> que buscas: luz colocada de forma intencional y con forma, no solo la que ya hay. Busca im&aacute;genes de referencia con luz fuerte, direccional y fuera de c&aacute;mara.")
                + note("&iquest;Fotografiando al aire libre bajo el sol fuerte? Tambi&eacute;n puedes necesitar <strong>filtros ND</strong> para controlar la exposici&oacute;n, y un <strong>scrim</strong> con un asistente, un compa&ntilde;ero o un familiar, para suavizar o bloquear el sol. Pl&aacute;nealo en tu mood board."))
        else:
            es+=card("TU ILUMINACI&Oacute;N","Trabaja con la Luz que Tienes",
                para("En Fotograf&iacute;a 1, <strong>no est&aacute;s obligado</strong> a usar flash fuera de c&aacute;mara, estrobos ni modificadores. Trabaja con la luz natural del espacio de tu persona. La luz real y honesta es parte de contar una historia verdadera.")
                + para("Si quieres lograr im&aacute;genes de mayor calidad, hay <strong>reflectores y scrims</strong> disponibles para rebotar luz hacia las sombras o suavizar el sol fuerte. &Uacute;salos si ayudan a tu foto, para ti son opcionales. Deja que tu investigaci&oacute;n y tu mood board muestren la luz con la que de verdad puedes trabajar."))
        es+=moodboard_downloads(True, ZIP_ES)
        es+=card("BUSCA IM&Aacute;GENES DE EJEMPLO / RE&Uacute;NE TU INSPO","Busca Im&aacute;genes de Ejemplo en Internet",
            para("En el Paso 02 pensaste en tres personas. Ahora <strong>elige a la que tenga la historia m&aacute;s fuerte</strong>, la que de verdad vas a fotografiar, y enf&oacute;cate en ella. Luego <strong>busca en internet</strong> <strong>seis fotos de ejemplo</strong> que se parezcan al tipo de im&aacute;genes que quieres hacer para tu serie de tres fotos, dos opciones para cada una de tus tres fotos:")
            + bullets([
                ("2 para el retrato ambiental:","dos ejemplos en internet de una persona en su propio espacio, como se ver&aacute; tu Imagen 1."),
                ("2 para la imagen de apoyo cercana:","dos ejemplos en internet de una foto cercana y cerrada de alguien en acci&oacute;n, como tu Imagen 2."),
                ("2 para la imagen de apoyo abierta:","dos ejemplos en internet de una foto m&aacute;s abierta de la acci&oacute;n o la escena, como tu Imagen 3."),
            ])
            + para("Son <strong>seis fotos de ejemplo</strong> en total, dos opciones para cada una de tus tres fotos, para que elijas la mejor idea para cada una. Gu&aacute;rdalas en la carpeta <strong>Inspo_Images</strong> dentro de la carpeta del proyecto Important_Person que descargaste arriba.")
            + note("<strong>No est&aacute;s buscando en la galer&iacute;a de tu tel&eacute;fono, y estas no son fotos de tu persona.</strong> Est&aacute;s buscando <strong>en internet</strong> im&aacute;genes de ejemplo que muestren el estilo que quieres, para tener un plan claro antes de capturar tus propias fotos despu&eacute;s.")
            + framed(MOODBOARD_EXAMPLE,"El mood board terminado del Sr. Silva en honor a su padre, David Silva, con dos opciones para cada una de las tres fotos")
            + '<div style="font-size:11pt;color:#80e0e0;text-align:center;margin-top:8px;opacity:0.9;line-height:1.45;">El mood board terminado del Sr. Silva para su padre, David Silva: dos opciones para el retrato ambiental y las dos im&aacute;genes de apoyo.</div>')
        es+=deliverables_box(True,
            [("1 mood board (JPG):","tu mood board terminado de la persona que elegiste, con su nombre abajo a la derecha, exportado como JPG y subido a esta tarea de Canvas.")])
        es+=card("CONSTR&Uacute;YELO EN PHOTOSHOP","Haz Tu Mood Board",
            para("Ya tienes a tu persona y tus seis im&aacute;genes de referencia. Ahora construye tu mood board. <strong>Habla con el Sr. Silva sobre a qui&eacute;n elegiste.</strong> &Eacute;l pasar&aacute; la pr&oacute;xima semana a ver a tu persona y tus im&aacute;genes de inspiraci&oacute;n, para saber a qui&eacute;n elegiste y qu&eacute; planeas capturar.")
            + bullets([
                ("Abre la plantilla:","en la carpeta del proyecto que descargaste arriba, <strong>haz doble clic en Important_Person_Mood_Board.psd</strong> para abrirlo en Photoshop."),
                ("Coloca tus im&aacute;genes:","ve a <strong>Archivo &gt; Colocar incrustado</strong> y agrega tus seis im&aacute;genes de referencia, dos por cada una de tus tres fotos planeadas. Acom&oacute;dalas para llenar el tablero, como el ejemplo del Sr. Silva de arriba."),
                ("Agrega el nombre:","en el campo <strong>Name:</strong> de abajo a la derecha, escribe el nombre de tu persona importante."),
                ("Guarda una copia como JPG:","ve a <strong>Archivo &gt; Guardar una copia</strong>, cambia el formato a <strong>JPG</strong> y gu&aacute;rdalo en tu carpeta del proyecto."),
                ("Sube el JPG:","sube tu mood board JPG a esta tarea de Canvas."),
            ]))
        es+=next_up("A CONTINUACI&Oacute;N &middot; PASO 04 - Storyboard y Tratamiento","Con tu persona elegida y tu visi&oacute;n lista, planea tus tres im&aacute;genes en papel: dibuja cada una y escribe su plan completo.")

        stepnav=f'<a href="{S2}" class="silva-step-btn">&#8592; Step 02</a> <a href="{S4}" class="silva-step-btn">Step 04 &#8594;</a>'
        bottom=f'<div class="silva-bottom-nav"><a href="{S2}" class="silva-bottom-btn">&#8592; Step 02</a><a href="{S4}" class="silva-bottom-btn">Step 04 &#8594;</a></div>'
        return wrap_page(f"Step 3: Mood Board | The Important Person Project | {CL_EN} | PVHS", nav("Step 03",dots_for(2),stepnav), top_wrap(en,es), bottom)

    # ================= STEP 04: Storyboard & Treatment (plan the series, hand journal) =================
    def step04():
        en=banner(f"Project {PROJNUM} &bull; Step 04","Storyboard Your Three Images",
            "Plan your series on paper before you pick up a camera. Sketch each image and write its plan.",
            "#espanol","Clic para Espa&ntilde;ol", HICON_SKETCH)
        en+=card("STEP 04 &middot; PLAN YOUR SERIES","Storyboard and Treatment",
            (float_right(S3_FLOAT,"A storyboard page with a hand sketch of a planned photo and a written plan beside it","Plan each image before you make it.") if HAVE_S3_FLOAT else "")
            + para("Before you photograph your important person, plan it. Real photographers call this <strong>pre-production</strong>, the thinking you do before the camera comes out. A strong plan makes a strong series.")
            + para("You will make two things in your journal for your series: a <strong>storyboard</strong> and a <strong>treatment</strong>.")
            + bullets([
                ("Storyboard:","a simple sketch of each of your three images. It does not need to be fancy. Draw a <strong>horizontal rectangle (landscape)</strong> for each frame, because all three photos are horizontal, then show where your person is, what is behind them, and what is happening."),
                ("Treatment:","a short written plan for each image. It describes exactly how you will make that photo. Treatment is the real industry word for your written plan."),
            ])
            + note("You chose your person in Step 02 and built your mood board in Step 03. Now plan the three photos you will take of them: one portrait and two of them in action."))
        en+=card("WHAT TO PLAN / EACH IMAGE","Write a Full Plan for All Three Images",
            para("Make one page for each of your three images. On every page, sketch the image inside a <strong>horizontal (landscape) rectangle</strong>, then write a paragraph that covers your full plan. Answer all of these:")
            + bullets([
                ("What is happening, and the feeling:","what is your person doing in this image, what story does it tell, and what should the viewer <strong>feel</strong> when they see it?"),
                ("Composition:","how will you frame it? Where will your person sit in the photo? Think about the rule of thirds, the foreground, and the background."),
                ("Lens and focal length:","name the lens you will use for this image, and the zoom. Use the lens guide below to choose. Close and tight on your person, or wide to show the whole scene?"),
                ("Aperture:","do you want a blurry background (a low f-number like f/2.8) or a sharp background that shows lots of their world (a higher f-number like <strong>f/8 or f/12</strong>)?"),
                (("Lighting, required for Photo 2:","plan how you will <strong>modify the light</strong> for each image. For every photo, will you use a <strong>reflector</strong>, the <strong>Godox AD200 Pro II</strong> portable strobe, the <strong>Smallrig 25W LD RGB</strong> light panel, or a <strong>combination</strong>? Shape the light on purpose, do not just use whatever light is already there.") if p2 else ("Lighting:","where will your light come from, and how will you shape it? Think about window light, open shade, or adding your own light.")),
            ])
            + note("Remember the three image plan: image 1 is a portrait, and images 2 and 3 are your person in action, doing what they do."))
        en+=resources_card("Pick a Lens for Each Image",
            para("In this class we use the Canon EOS R50. You have four lenses to choose from. Pick the best one for each of your three images, then <strong>name the lens in your treatment</strong>.")
            + para("You can use the <strong>same lens for more than one image</strong> if your story calls for it, or a <strong>different lens for each image</strong> for variety. It is your choice.")
            + lens_table(False)
            + pnote("The <strong>f-stop range</strong> above is how <strong>wide</strong> each lens opens, which sets how blurry the background can get. Every one of these lenses also closes down to <strong>f/22 or smaller</strong>, so with any of them you can still choose f/8 or f/12 for a sharp background."), False)
        en+=deliverables_box(False,
            [("3 storyboard pages (JPG):","a clear photo of each of your three storyboard pages, one per image, with a sketch and a full written plan on every page, uploaded to this Canvas assignment.")], files=3)
        en+=card("HOW TO TURN IT IN","Scan Your Storyboard Pages With Your iPad",
            para("Your storyboard is on paper, so take a photo of each page to turn it in. Use your <strong>school student iPad</strong> as a camera. This is how we scan paper work in this class.")
            + bullets([
                ("Lay each page flat:","good light, with no shadow across your sketch or your writing."),
                ("Take a photo with your student iPad:","fill the frame with the page and keep it straight, so your sketch and plan are easy to read."),
                ("Upload all three JPGs:","upload one photo for each image, three pages in all."),
            ]))
        en+=next_up("UP NEXT &middot; STEP 05 - Capture &amp; Contact","Photograph your series with your checked-out camera, offload your full take to RAW_Images, and build a 12-up contact sheet.")

        es=banner(f"Proyecto {PROJNUM} &bull; Paso 04","Haz el Storyboard de Tus Tres Im&aacute;genes",
            "Planea tu serie en papel antes de tomar la c&aacute;mara. Dibuja cada imagen y escribe su plan.",
            "#top","Back to English", HICON_SKETCH)
        es+=card("PASO 04 &middot; PLANEA TU SERIE","Storyboard y Tratamiento",
            (float_right(S3_FLOAT,"Una p&aacute;gina de storyboard con el dibujo a mano de una foto planeada y un plan escrito al lado","Planea cada imagen antes de hacerla.") if HAVE_S3_FLOAT else "")
            + para("Antes de fotografiar a tu persona importante, plan&eacute;alo. Los fot&oacute;grafos de verdad llaman a esto <strong>preproducci&oacute;n</strong>, el pensar que haces antes de sacar la c&aacute;mara. Un buen plan hace una buena serie.")
            + para("Har&aacute;s dos cosas en tu diario para tu serie: un <strong>storyboard</strong> y un <strong>tratamiento</strong>.")
            + bullets([
                ("Storyboard (gui&oacute;n gr&aacute;fico):","un dibujo sencillo de cada una de tus tres im&aacute;genes. No tiene que ser elegante. Dibuja un <strong>rect&aacute;ngulo horizontal (apaisado)</strong> para cada cuadro, porque las tres fotos son horizontales, y muestra d&oacute;nde est&aacute; tu persona, qu&eacute; hay detr&aacute;s y qu&eacute; est&aacute; pasando."),
                ("Tratamiento (treatment):","un plan corto escrito para cada imagen. Describe exactamente c&oacute;mo vas a hacer esa foto. Tratamiento es la palabra profesional para tu plan escrito."),
            ])
            + note("Elegiste a tu persona en el Paso 02 y creaste tu mood board en el Paso 03. Ahora planeas las tres fotos que le tomar&aacute;s: un retrato y dos de ella en acci&oacute;n."))
        es+=card("QU&Eacute; PLANEAR / CADA IMAGEN","Escribe un Plan Completo para las Tres Im&aacute;genes",
            para("Haz una p&aacute;gina para cada una de tus tres im&aacute;genes. En cada p&aacute;gina, dibuja la imagen dentro de un <strong>rect&aacute;ngulo horizontal (apaisado)</strong>, luego escribe un p&aacute;rrafo con tu plan completo. Contesta todo esto:")
            + bullets([
                ("Qu&eacute; est&aacute; pasando y qu&eacute; se siente:","&iquest;qu&eacute; hace tu persona en esta imagen, qu&eacute; historia cuenta y qu&eacute; debe <strong>sentir</strong> quien la ve?"),
                ("Composici&oacute;n:","&iquest;c&oacute;mo vas a encuadrar? &iquest;D&oacute;nde estar&aacute; tu persona en la foto? Piensa en la regla de los tercios, el primer plano y el fondo."),
                ("Lente y distancia focal:","nombra el lente que usar&aacute;s para esta imagen, y el zoom. Usa la gu&iacute;a de lentes de abajo para elegir. &iquest;Cerca y cerrado sobre tu persona, o abierto para mostrar toda la escena?"),
                ("Apertura:","&iquest;quieres un fondo borroso (un n&uacute;mero f bajo como f/2.8) o un fondo n&iacute;tido que muestre mucho de su mundo (un n&uacute;mero f m&aacute;s alto como <strong>f/8 o f/12</strong>)?"),
                (("Iluminaci&oacute;n, obligatoria en Foto 2:","planea c&oacute;mo vas a <strong>modificar la luz</strong> en cada imagen. Para cada foto, &iquest;usar&aacute;s un <strong>reflector</strong>, el estrobo port&aacute;til <strong>Godox AD200 Pro II</strong>, el panel de luz <strong>Smallrig 25W LD RGB</strong>, o una <strong>combinaci&oacute;n</strong>? Da forma a la luz a prop&oacute;sito, no uses solo la luz que ya hay.") if p2 else ("Iluminaci&oacute;n:","&iquest;de d&oacute;nde vendr&aacute; tu luz y c&oacute;mo la vas a controlar? Piensa en luz de ventana, sombra abierta o agregar tu propia luz.")),
            ])
            + note("Recuerda el plan de tres im&aacute;genes: la imagen 1 es un retrato, y las im&aacute;genes 2 y 3 son tu persona en acci&oacute;n, haciendo lo que hace."))
        es+=resources_card("Elige un Lente para Cada Imagen",
            para("En esta clase usamos la Canon EOS R50. Tienes cuatro lentes para elegir. Escoge el mejor para cada una de tus tres im&aacute;genes y luego <strong>nombra el lente en tu tratamiento</strong>.")
            + para("Puedes usar el <strong>mismo lente para m&aacute;s de una imagen</strong> si tu historia lo pide, o un <strong>lente diferente para cada imagen</strong> para dar variedad. T&uacute; decides.")
            + lens_table(True)
            + pnote("El <strong>rango de n&uacute;mero f</strong> de arriba es qu&eacute; tan <strong>abierto</strong> llega cada lente, lo que define qu&eacute; tan borroso puede quedar el fondo. Todos estos lentes tambi&eacute;n se cierran hasta <strong>f/22 o m&aacute;s</strong>, as&iacute; que con cualquiera puedes elegir f/8 o f/12 para un fondo n&iacute;tido."), True)
        es+=deliverables_box(True,
            [("3 p&aacute;ginas de storyboard (JPG):","una foto clara de cada una de tus tres p&aacute;ginas de storyboard, una por imagen, con un dibujo y un plan escrito completo en cada p&aacute;gina, subida a esta tarea de Canvas.")], files=3)
        es+=card("C&Oacute;MO ENTREGARLO","Escanea Tus P&aacute;ginas de Storyboard con Tu iPad",
            para("Tu storyboard est&aacute; en papel, as&iacute; que toma una foto de cada p&aacute;gina para entregarlo. Usa tu <strong>iPad escolar de estudiante</strong> como c&aacute;mara. As&iacute; escaneamos el trabajo en papel en esta clase.")
            + bullets([
                ("Pon cada p&aacute;gina plana:","buena luz, sin que una sombra cruce tu dibujo o tu texto."),
                ("Toma una foto con tu iPad de estudiante:","llena el encuadre con la p&aacute;gina y mantenla derecha, para que tu dibujo y tu plan se lean f&aacute;cil."),
                ("Sube las tres JPG:","sube una foto por cada imagen, tres p&aacute;ginas en total."),
            ]))
        es+=next_up("A CONTINUACI&Oacute;N &middot; PASO 05 - Captura y Contacto","Fotograf&iacute;a tu serie con tu c&aacute;mara prestada, descarga tu toma completa a RAW_Images y arma una hoja de contactos de 12.")

        stepnav=f'<a href="{S3}" class="silva-step-btn">&#8592; Step 03</a> <a href="{S5}" class="silva-step-btn">Step 05 &#8594;</a>'
        bottom=f'<div class="silva-bottom-nav"><a href="{S3}" class="silva-bottom-btn">&#8592; Step 03</a><a href="{S5}" class="silva-bottom-btn">Step 05 &#8594;</a></div>'
        return wrap_page(f"Step 4: Storyboard and Treatment | The Important Person Project | {CL_EN} | PVHS", nav("Step 04",dots_for(3),stepnav), top_wrap(en,es), bottom)

    # ================= STEP 05: Capture & Contact (make the photos, offload, 12-up contact sheet) =================
    def step05():
        en=banner(f"Project {PROJNUM} &bull; Step 05","Capture &amp; Contact",
            "Photograph your series, offload your full take, and build a 12-up contact sheet.",
            "#espanol","Clic para Espa&ntilde;ol", HICON_CAMERA_KIT)
        en+=card("STEP 05 &middot; MAKE THE PHOTOS","Capture Your Series",
            (float_right(S5_FLOAT,"A student photographing their important person with a checked-out camera","Follow your storyboard: a portrait and two images in action.") if HAVE_S5_FLOAT else "")
            + para("Your plan is ready. Now you photograph your important person with your <strong>checked-out camera kit</strong>. Follow your storyboard from Step 04: your portrait and two images of them in action.")
            + para("Capture a <strong>full take</strong>, more than three photos. Try different angles, distances, and moments so you have strong options to choose from. A real photographer always captures more than they keep.")
            + note("Make your three planned images, and give yourself extra frames of each. More options now means a stronger final three later.")
            + (note("<strong>Photo 2: shape the light on every image.</strong> As you planned in your Step 04 treatment, use a light modifier for each photo: a reflector, the Godox AD200 Pro II strobe, or the Smallrig 25W LD RGB panel, or a combination.") if p2 else ""))
        en+=deliverables_box(False,
            [("1 contact sheet (high-resolution JPG):","a 12-up contact sheet of your full take, uploaded to this Canvas assignment.")])
        en+=card("OFFLOAD YOUR PHOTOS","Move Your Full Take to RAW_Images",
            para("Get every photo off the camera and into your project folder so nothing gets lost.")
            + steps([
                ("Connect your camera or card.","Use the cable, or put the memory card in a card reader on your Mac."),
                ("Open your project folder in Finder.","Find the <strong>Important_Person</strong> folder you downloaded on the Overview."),
                ("Copy every photo into RAW_Images.","Drag your whole take into the <strong>RAW_Images</strong> folder inside that project folder. Keep them all, not just three."),
            ])
            + note("Offload your <strong>full take</strong>, every photo you captured. You choose your best three later, in the next step."))
        en+=card("BUILD YOUR CONTACT SHEET","Make a 12-Up Contact Sheet",
            para("A <strong>contact sheet</strong> is one page that shows all your photos as small thumbnails, so you and your teacher can see your whole take at a glance. You make a <strong>12-up</strong> sheet, 12 photos per page.")
            + steps([
                ("Import RAW_Images into Lightroom Classic.","Open Lightroom Classic, click Import, and bring in your RAW_Images folder."),
                ("Select all your photos.","Edit menu &rarr; Select All, so your whole take is on the sheet."),
                ("Open the Print module and pick the 12-Up Contact Sheet preset.","If you do not see it, install it first (see the resource below)."),
                ("Print to a high-resolution JPG.","Set Print To: JPEG File, then click Print to File. The preset already saves a high-resolution JPG for you."),
                ("Name it and upload.","Name it LastName_First_ImportantPerson_ContactSheet.jpg, then upload the JPG to this Canvas assignment."),
            ])
            + cs_note_12up(False))
        en+=resources_card("Contact Sheet Preset",
            pnote('Need the 12-Up preset? <a href="'+CS_INSTALL_VIDEO+'" target="_blank" rel="noopener" style="color:#c4b5fd;"><strong>Watch the install video</strong></a>, then add it to Lightroom Classic &rarr; Print module. You set these up back in the Image Series module.'), False)
        en+=next_up("UP NEXT &middot; STEP 06 - Cull &amp; Edit","Next you cull your full take down to your three strongest images, give them a light edit, and turn in a 6-up contact sheet with your final three.")

        es=banner(f"Proyecto {PROJNUM} &bull; Paso 05","Captura y Contacto",
            "Fotograf&iacute;a tu serie, descarga tu toma completa y arma una hoja de contactos de 12.",
            "#top","Back to English", HICON_CAMERA_KIT)
        es+=card("PASO 05 &middot; HAZ LAS FOTOS","Captura Tu Serie",
            (float_right(S5_FLOAT,"Un estudiante fotografiando a su persona importante con una c&aacute;mara prestada","Sigue tu storyboard: un retrato y dos im&aacute;genes en acci&oacute;n.") if HAVE_S5_FLOAT else "")
            + para("Tu plan est&aacute; listo. Ahora fotograf&iacute;as a tu persona importante con tu <strong>kit de c&aacute;mara prestado</strong>. Sigue tu storyboard del Paso 04: tu retrato y dos im&aacute;genes de ella en acci&oacute;n.")
            + para("Captura una <strong>toma completa</strong>, m&aacute;s de tres fotos. Prueba diferentes &aacute;ngulos, distancias y momentos para tener buenas opciones. Un fot&oacute;grafo de verdad siempre captura m&aacute;s de lo que conserva.")
            + note("Haz tus tres im&aacute;genes planeadas, y date cuadros extra de cada una. M&aacute;s opciones ahora significan mejores tres finales despu&eacute;s.")
            + (note("<strong>Foto 2: da forma a la luz en cada imagen.</strong> Como lo planeaste en tu tratamiento del Paso 04, usa un modificador de luz para cada foto: un reflector, el estrobo Godox AD200 Pro II, o el panel Smallrig 25W LD RGB, o una combinaci&oacute;n.") if p2 else ""))
        es+=deliverables_box(True,
            [("1 hoja de contactos (JPG de alta resoluci&oacute;n):","una hoja de contactos de 12 de tu toma completa, subida a esta tarea de Canvas.")])
        es+=card("DESCARGA TUS FOTOS","Mueve Tu Toma Completa a RAW_Images",
            para("Saca todas las fotos de la c&aacute;mara y ll&eacute;valas a tu carpeta del proyecto para que no se pierda ninguna.")
            + steps([
                ("Conecta tu c&aacute;mara o tarjeta.","Usa el cable, o pon la tarjeta de memoria en un lector de tarjetas en tu Mac."),
                ("Abre tu carpeta del proyecto en Finder.","Busca la carpeta <strong>Important_Person</strong> que descargaste en el Resumen."),
                ("Copia cada foto a RAW_Images.","Arrastra toda tu toma a la carpeta <strong>RAW_Images</strong> dentro de esa carpeta del proyecto. Cons&eacute;rvalas todas, no solo tres."),
            ])
            + note("Descarga tu <strong>toma completa</strong>, cada foto que capturaste. Eliges tus mejores tres despu&eacute;s, en el siguiente paso."))
        es+=card("ARMA TU HOJA DE CONTACTOS","Haz una Hoja de Contactos de 12",
            para("Una <strong>hoja de contactos</strong> es una p&aacute;gina que muestra todas tus fotos como miniaturas, para que t&uacute; y tu maestro vean toda tu toma de un vistazo. Haces una hoja de <strong>12</strong>, 12 fotos por p&aacute;gina.")
            + steps([
                ("Importa RAW_Images a Lightroom Classic.","Abre Lightroom Classic, haz clic en Import (Importar) y trae tu carpeta RAW_Images."),
                ("Selecciona todas tus fotos.","Men&uacute; Edit (Editar) &rarr; Select All (Seleccionar todo), para que toda tu toma est&eacute; en la hoja."),
                ("Abre el m&oacute;dulo Print y elige el ajuste 12-Up Contact Sheet.","Si no lo ves, inst&aacute;lalo primero (mira el recurso de abajo)."),
                ("Imprime a un JPG de alta resoluci&oacute;n.","Pon Print To: JPEG File, luego haz clic en Print to File. El ajuste ya guarda un JPG de alta resoluci&oacute;n por ti."),
                ("N&oacute;mbrala y s&uacute;bela.","N&oacute;mbrala LastName_First_ImportantPerson_ContactSheet.jpg, luego sube el JPG a esta tarea de Canvas."),
            ])
            + cs_note_12up(True))
        es+=resources_card("Ajuste de Hoja de Contactos",
            pnote('&iquest;Necesitas el ajuste 12-Up? <a href="'+CS_INSTALL_VIDEO+'" target="_blank" rel="noopener" style="color:#c4b5fd;"><strong>Mira el video de instalaci&oacute;n</strong></a>, luego agr&eacute;galo a Lightroom Classic &rarr; m&oacute;dulo Print. Los configuraste en el m&oacute;dulo Image Series.'), True)
        es+=next_up("A CONTINUACI&Oacute;N &middot; PASO 06 - Selecciona y Edita","Despu&eacute;s eliges tu toma completa hasta tus tres im&aacute;genes m&aacute;s fuertes, les das una edici&oacute;n ligera y entregas una hoja de contactos de 6 con tus tres finales.")

        stepnav=f'<a href="{S4}" class="silva-step-btn">&#8592; Step 04</a> <a href="{S6}" class="silva-step-btn">Step 06 &#8594;</a>'
        bottom=f'<div class="silva-bottom-nav"><a href="{S4}" class="silva-bottom-btn">&#8592; Step 04</a><a href="{S6}" class="silva-bottom-btn">Step 06 &#8594;</a></div>'
        return wrap_page(f"Step 5: Capture and Contact | The Important Person Project | {CL_EN} | PVHS", nav("Step 05",dots_for(4),stepnav), top_wrap(en,es), bottom)

    # ================= STEP 06: Cull & Edit (select the three, edit, 6-up contact sheet) =================
    def step06():
        en=banner(f"Project {PROJNUM} &bull; Step 06","Cull &amp; Edit",
            "Select your three strongest images, give them a clean edit, and build a 6-up contact sheet.",
            "#espanol","Clic para Espa&ntilde;ol", HICON_DESIGN)
        en+=card("STEP 06 &middot; CHOOSE AND EDIT","Select Your Final Three, Then Edit",
            (float_right(S6_FLOAT,"A student choosing three photos from a full take on screen","Cull down to the three photos that tell your story best.") if HAVE_S6_FLOAT else "")
            + para("You captured a full take. Now you <strong>cull</strong>, which means you select your strongest work and let the rest go. Choose the <strong>three images</strong> that tell your story best: your environmental portrait, your close action, and your wide action.")
            + para("Then <strong>edit</strong> your three selections in Lightroom. Set the exposure, contrast, and color so each photo looks its best and the three feel like one honest set.")
            + note("Pick the three that work together as a story, not just three photos you like. One portrait, one close, one wide."))
        en+=deliverables_box(False,
            [("3 edited images (high-resolution JPG):","your three final selections, edited in Lightroom and exported as high-resolution JPGs."),
             ("1 contact sheet (high-resolution JPG):","a 6-up contact sheet with your three edited images on it, printed to file as a high-resolution JPG.")], files=4)
        en+=card("CULL YOUR TAKE","Select Your Three Strongest Images",
            para("Work in Lightroom Classic to find your best three.")
            + steps([
                ("Look at your whole take.","In the Library, click through every photo. Compare them, do not just grab the first ones."),
                ("Flag your favorites.","Press P to flag a photo. Flag more than three at first, then narrow down."),
                ("Choose your final three.","One environmental portrait, one close action, and one wide action: the three that tell your story best together."),
            ])
            + note("Remember: these are your <strong>selections</strong>, the three strongest images, not just the first three you took."))
        en+=card("EDIT YOUR THREE","Give Them a Clean Edit",
            para("In the Develop module, edit each of your three images so they look their best and feel like one set.")
            + bullets([
                ("Set exposure and contrast:","get the brightness right, then add contrast so the photo has depth."),
                ("Fix the color:","set a clean white balance and let the real colors of the moment come through."),
                ("Keep it honest:","edit to make your photo stronger, not to fake it. Your story is true, so keep it real."),
            ])
            + (note("<strong>Photo 2:</strong> edit to honor the light you shaped. Keep your off-camera lighting looking clean and intentional, so the work you put into it shows.") if p2 else ""))
        en+=card("EXPORT AND NAME YOUR FILES","Export High-Resolution JPGs",
            para("Export your final three as high-resolution JPGs, named by what each photo is, so your teacher knows your work.")
            + steps([
                ("Select your three edited photos.","In the Library, click all three."),
                ("Export as JPG.","File &rarr; Export. Set the format to JPEG and the quality high."),
                ("Name them by last name and image.","LastName_First_EnvironmentalPortrait.jpg, LastName_First_CloseAction.jpg, LastName_First_WideAction.jpg."),
                ("Upload all three.","Upload your three edited JPG files to this Canvas assignment."),
            ]))
        en+=card("BUILD YOUR CONTACT SHEET","Make a 6-Up Contact Sheet",
            para("Last, make a <strong>6-up contact sheet</strong> with your three edited images on it. This shows your three final photos together on one page.")
            + steps([
                ("Load your three edited images.","In Lightroom Classic, select your three final edited photos in the Library."),
                ("Open the Print module and pick the 6-Up Contact Sheet preset.","If you do not see it, install it first (see the resource below)."),
                ("Print to file as a JPG.","Click Print to File. The preset already saves a high-resolution JPG, so you never choose the format."),
                ("Name it and upload.","Name it <strong>6 Up Important Person</strong> plus your name, like <strong>6 Up Important Person Jane Smith</strong>. Then upload the JPG to this Canvas assignment."),
            ])
            + cs_note_6up(False))
        en+=resources_card("Contact Sheet Preset",
            pnote('Need the 6-Up preset? <a href="'+CS_INSTALL_VIDEO+'" target="_blank" rel="noopener" style="color:#c4b5fd;"><strong>Watch the install video</strong></a>, then add it to Lightroom Classic &rarr; Print module. You set these up back in the Image Series module.'), False)
        en+=next_up("UP NEXT &middot; STEP 07 - Present &amp; Reflect","Build your PowerPoint, present your photo essay to the class, and finish with your reflection.")

        es=banner(f"Proyecto {PROJNUM} &bull; Paso 06","Selecciona y Edita",
            "Elige tus tres im&aacute;genes m&aacute;s fuertes, dales una edici&oacute;n limpia y arma una hoja de contactos de 6.",
            "#top","Back to English", HICON_DESIGN)
        es+=card("PASO 06 &middot; ELIGE Y EDITA","Selecciona Tus Tres Finales y Luego Edita",
            (float_right(S6_FLOAT,"Una estudiante eligiendo tres fotos de una toma completa en la pantalla","Selecciona las tres fotos que mejor cuentan tu historia.") if HAVE_S6_FLOAT else "")
            + para("Capturaste una toma completa. Ahora <strong>seleccionas</strong>, que significa elegir tu trabajo m&aacute;s fuerte y dejar ir el resto. Elige las <strong>tres im&aacute;genes</strong> que mejor cuentan tu historia: tu retrato ambiental, tu acci&oacute;n cercana y tu acci&oacute;n abierta.")
            + para("Luego <strong>edita</strong> tus tres selecciones en Lightroom. Ajusta la exposici&oacute;n, el contraste y el color para que cada foto se vea lo mejor posible y las tres se sientan como un solo conjunto honesto.")
            + note("Elige las tres que funcionen juntas como una historia, no solo tres fotos que te gustan. Un retrato, una cercana, una abierta."))
        es+=deliverables_box(True,
            [("3 im&aacute;genes editadas (JPG de alta resoluci&oacute;n):","tus tres selecciones finales, editadas en Lightroom y exportadas como JPG de alta resoluci&oacute;n."),
             ("1 hoja de contactos (JPG de alta resoluci&oacute;n):","una hoja de contactos de 6 con tus tres im&aacute;genes editadas, impresa a archivo como JPG de alta resoluci&oacute;n.")], files=4)
        es+=card("SELECCIONA TU TOMA","Elige Tus Tres Im&aacute;genes M&aacute;s Fuertes",
            para("Trabaja en Lightroom Classic para encontrar tus mejores tres.")
            + steps([
                ("Mira toda tu toma.","En la Biblioteca, revisa cada foto. Compara, no solo tomes las primeras."),
                ("Marca tus favoritas.","Presiona P para marcar una foto. Marca m&aacute;s de tres al principio y luego reduce."),
                ("Elige tus tres finales.","Un retrato ambiental, una acci&oacute;n cercana y una acci&oacute;n abierta: las tres que mejor cuentan tu historia juntas."),
            ])
            + note("Recuerda: estas son tus <strong>selecciones</strong>, las tres im&aacute;genes m&aacute;s fuertes, no solo las primeras tres que tomaste."))
        es+=card("EDITA TUS TRES","Dales una Edici&oacute;n Limpia",
            para("En el m&oacute;dulo Develop (Revelar), edita cada una de tus tres im&aacute;genes para que se vean lo mejor posible y se sientan como un conjunto.")
            + bullets([
                ("Ajusta exposici&oacute;n y contraste:","deja bien el brillo, luego agrega contraste para que la foto tenga profundidad."),
                ("Corrige el color:","pon un balance de blancos limpio y deja que salgan los colores reales del momento."),
                ("Mant&eacute;nlo honesto:","edita para hacer m&aacute;s fuerte tu foto, no para fingirla. Tu historia es verdadera, as&iacute; que mant&eacute;nla real."),
            ])
            + (note("<strong>Foto 2:</strong> edita para honrar la luz que creaste. Mant&eacute;n tu luz fuera de c&aacute;mara limpia e intencional, para que se note el trabajo que hiciste.") if p2 else ""))
        es+=card("EXPORTA Y NOMBRA TUS ARCHIVOS","Exporta JPG de Alta Resoluci&oacute;n",
            para("Exporta tus tres finales como JPG de alta resoluci&oacute;n, nombradas por lo que es cada foto, para que tu maestro reconozca tu trabajo.")
            + steps([
                ("Selecciona tus tres fotos editadas.","En la Biblioteca, haz clic en las tres."),
                ("Exporta como JPG.","File (Archivo) &rarr; Export (Exportar). Pon el formato en JPEG y la calidad alta."),
                ("N&oacute;mbralas por apellido e imagen.","LastName_First_EnvironmentalPortrait.jpg, LastName_First_CloseAction.jpg, LastName_First_WideAction.jpg."),
                ("Sube las tres.","Sube tus tres archivos JPG editados a esta tarea de Canvas."),
            ]))
        es+=card("ARMA TU HOJA DE CONTACTOS","Haz una Hoja de Contactos de 6",
            para("Por &uacute;ltimo, haz una <strong>hoja de contactos de 6</strong> con tus tres im&aacute;genes editadas. Muestra tus tres fotos finales juntas en una p&aacute;gina.")
            + steps([
                ("Carga tus tres im&aacute;genes editadas.","En Lightroom Classic, selecciona tus tres fotos finales editadas en la Biblioteca."),
                ("Abre el m&oacute;dulo Print y elige el ajuste 6-Up Contact Sheet.","Si no lo ves, inst&aacute;lalo primero (mira el recurso de abajo)."),
                ("Imprime a archivo como JPG.","Haz clic en Print to File (Imprimir a archivo). El ajuste ya guarda un JPG de alta resoluci&oacute;n, as&iacute; que nunca eliges el formato."),
                ("N&oacute;mbrala y s&uacute;bela.","N&oacute;mbrala <strong>6 Up Important Person</strong> y tu nombre, como <strong>6 Up Important Person Jane Smith</strong>. Luego sube el JPG a esta tarea de Canvas."),
            ])
            + cs_note_6up(True))
        es+=resources_card("Ajuste de Hoja de Contactos",
            pnote('&iquest;Necesitas el ajuste 6-Up? <a href="'+CS_INSTALL_VIDEO+'" target="_blank" rel="noopener" style="color:#c4b5fd;"><strong>Mira el video de instalaci&oacute;n</strong></a>, luego agr&eacute;galo a Lightroom Classic &rarr; m&oacute;dulo Print. Los configuraste en el m&oacute;dulo Image Series.'), True)
        es+=next_up("A CONTINUACI&Oacute;N &middot; PASO 07 - Presenta y Reflexiona","Arma tu PowerPoint, presenta tu ensayo fotogr&aacute;fico a la clase y termina con tu reflexi&oacute;n.")

        stepnav=f'<a href="{S5}" class="silva-step-btn">&#8592; Step 05</a> <a href="{S7}" class="silva-step-btn">Step 07 &#8594;</a>'
        bottom=f'<div class="silva-bottom-nav"><a href="{S5}" class="silva-bottom-btn">&#8592; Step 05</a><a href="{S7}" class="silva-bottom-btn">Step 07 &#8594;</a></div>'
        return wrap_page(f"Step 6: Cull and Edit | The Important Person Project | {CL_EN} | PVHS", nav("Step 06",dots_for(5),stepnav), top_wrap(en,es), bottom)

    # ================= STEP 07: Present & Reflect (finish the PowerPoint, present, reflect) =================
    def step07():
        # Build the PowerPoint build-steps and present-steps, branching the lighting page for Photo 2.
        build_steps_en=[
            ("Fill the cover page.","Add a photo of your important person, a self-portrait of you, and your name, period, and course."),
            ("Place your three photos.","Put your environmental portrait, your close action, and your wide action each on its own page, and write a short caption that tells that part of the story."),
        ]
        if p2: build_steps_en.append(("Fill your lighting and process page.","Tell how you lit each image: which lights you used, where you placed them, and how shaping the light raised your work to a Photography 2 level."))
        build_steps_en+=[
            ("Fill the reflection page.","Answer the reflection questions on the closing page."),
            ("Export a PDF and upload.","In PowerPoint, go to File &gt; Export and choose PDF, then upload the PDF to this Canvas assignment."),
        ]
        present_en=[
            ("Introduce your person:","who they are and how they are part of your life right now."),
            ("Walk through your three photos:","say what each one shows: who they are, them up close, and the wider moment."),
        ]
        if p2: present_en.append(("Explain your lighting:","show how you shaped the light and why it made your photos stronger."))
        present_en.append(("End with your reflection:","why you chose them, and what you want people to feel."))

        en=banner(f"Project {PROJNUM} &bull; Step 07","Present &amp; Reflect",
            "Build your PowerPoint, present your photo essay to the class, and finish with your reflection.",
            "#espanol","Clic para Espa&ntilde;ol", HICON_REFLECT)
        en+=card("STEP 07 &middot; FINISH AND PRESENT","Tell Your Story, Out Loud",
            (float_right(S7_FLOAT,"A student presenting their three photo essay to the class","Present your three photos and tell your person&rsquo;s story.") if HAVE_S7_FLOAT else "")
            + para("Time to bring it all together. You will finish your <strong>PowerPoint</strong>, present your three photo essay to the class, and turn in a PDF. This is where your whole project comes to life.")
            + para("Your PowerPoint shows your three photos together, so everyone can see the story you told and feel why this person matters to you."))
        en+=deliverables_box(False,
            [("Your finished PowerPoint, exported as a PDF:", ("finish every page (cover, your three photos, your lighting and process page, and the reflection), export it as a PDF, and upload the PDF to this Canvas assignment. You also present your PowerPoint to the class." if p2 else "finish every page (cover, your three photos, and the reflection), export it as a PDF, and upload the PDF to this Canvas assignment. You also present your PowerPoint to the class."))])
        en+=ip_deck_showcase(False, DECK_PREVIEW, p2)
        en+=card("BUILD YOUR POWERPOINT","Add Your Photos and Your Words",
            para("Open the PowerPoint template from your project folder and fill it in.")
            + steps(build_steps_en))
        if p2:
            en+=card("PHOTO 2 &middot; YOUR LIGHTING PAGE","Reflect on How You Used Light",
                para("In Photography 2, lighting is what lifts your work above Photography 1. Your PowerPoint has a <strong>My Lighting and Process</strong> page just for this. Use it to reflect on how you brought light into your captures.")
                + bullets([
                    ("What you used:","which lights did you use: a reflector, the Godox AD200 Pro II strobe, the Smallrig 25W RGB panel, or a combination?"),
                    ("How you shaped it:","where did you place your light, and how did you shape it for each image?"),
                    ("Why it matters:","how did lighting your images on purpose make them stronger than natural-light photos?"),
                ])
                + note("This is your Photography 2 edge. Photography 1 works with the light that is already there. You create and shape your own light, and your reflection should show that you did."))
        en+=card("PRESENT TO THE CLASS","Share Your Photo Essay Out Loud",
            para("Present your photo essay to the class. Keep it short and clear, about <strong>2 to 3 minutes</strong>.")
            + bullets(present_en)
            + note("Speak clearly and look up at your classmates. You know this person and this story better than anyone in the room."))
        en+=card("REFLECTION &middot; CLOSING PAGE","Finish With an Honest Reflection",
            para("Your last page is your <strong>reflection</strong>. Answer these in a few honest sentences:")
            + bullets([
                ("Who they are:","who is your important person, and how are they part of your life right now?"),
                ("Why you chose them:","why did you choose this person for your photo essay?"),
                ("What you want people to feel:","what do you want people to feel about them when they see your three photos?"),
            ]))
        en+=next_up("YOU DID IT &middot; PROJECT COMPLETE","You honored someone who matters, told their story in three photos, and shared it. That is what real photographers do.")

        build_steps_es=[
            ("Llena la p&aacute;gina de portada.","Agrega una foto de tu persona importante, un autorretrato tuyo, y tu nombre, periodo y curso."),
            ("Coloca tus tres fotos.","Pon tu retrato ambiental, tu acci&oacute;n cercana y tu acci&oacute;n abierta cada una en su propia p&aacute;gina, y escribe una leyenda corta que cuente esa parte de la historia."),
        ]
        if p2: build_steps_es.append(("Llena tu p&aacute;gina de iluminaci&oacute;n y proceso.","Cuenta c&oacute;mo iluminaste cada imagen: qu&eacute; luces usaste, d&oacute;nde las colocaste y c&oacute;mo dar forma a la luz subi&oacute; tu trabajo al nivel de Fotograf&iacute;a 2."))
        build_steps_es+=[
            ("Llena la p&aacute;gina de reflexi&oacute;n.","Responde las preguntas de reflexi&oacute;n en la p&aacute;gina final."),
            ("Exporta un PDF y s&uacute;belo.","En PowerPoint, ve a File (Archivo) &gt; Export (Exportar) y elige PDF, luego sube el PDF a esta tarea de Canvas."),
        ]
        present_es=[
            ("Presenta a tu persona:","qui&eacute;n es y c&oacute;mo es parte de tu vida ahora mismo."),
            ("Recorre tus tres fotos:","di qu&eacute; muestra cada una: qui&eacute;n es, de cerca, y el momento m&aacute;s abierto."),
        ]
        if p2: present_es.append(("Explica tu iluminaci&oacute;n:","muestra c&oacute;mo diste forma a la luz y por qu&eacute; hizo m&aacute;s fuertes tus fotos."))
        present_es.append(("Termina con tu reflexi&oacute;n:","por qu&eacute; la elegiste y qu&eacute; quieres que la gente sienta."))

        es=banner(f"Proyecto {PROJNUM} &bull; Paso 07","Presenta y Reflexiona",
            "Arma tu PowerPoint, presenta tu ensayo fotogr&aacute;fico a la clase y termina con tu reflexi&oacute;n.",
            "#top","Back to English", HICON_REFLECT)
        es+=card("PASO 07 &middot; TERMINA Y PRESENTA","Cuenta Tu Historia, en Voz Alta",
            (float_right(S7_FLOAT,"Un estudiante presentando su ensayo fotogr&aacute;fico de tres im&aacute;genes a la clase","Presenta tus tres fotos y cuenta la historia de tu persona.") if HAVE_S7_FLOAT else "")
            + para("Hora de unir todo. Vas a terminar tu <strong>PowerPoint</strong>, presentar tu ensayo fotogr&aacute;fico de tres im&aacute;genes a la clase y entregar un PDF. Aqu&iacute; es donde cobra vida todo tu proyecto.")
            + para("Tu PowerPoint muestra tus tres fotos juntas, para que todos vean la historia que contaste y sientan por qu&eacute; esta persona es importante para ti."))
        es+=deliverables_box(True,
            [("Tu PowerPoint terminado, exportado como PDF:", ("termina todas las p&aacute;ginas (portada, tus tres fotos, tu p&aacute;gina de iluminaci&oacute;n y proceso, y la reflexi&oacute;n), exp&oacute;rtalo como PDF y sube el PDF a esta tarea de Canvas. Tambi&eacute;n presentas tu PowerPoint a la clase." if p2 else "termina todas las p&aacute;ginas (portada, tus tres fotos y la reflexi&oacute;n), exp&oacute;rtalo como PDF y sube el PDF a esta tarea de Canvas. Tambi&eacute;n presentas tu PowerPoint a la clase."))])
        es+=ip_deck_showcase(True, DECK_PREVIEW, p2)
        es+=card("ARMA TU POWERPOINT","Agrega Tus Fotos y Tus Palabras",
            para("Abre la plantilla de PowerPoint de tu carpeta del proyecto y ll&eacute;nala.")
            + steps(build_steps_es))
        if p2:
            es+=card("FOTO 2 &middot; TU P&Aacute;GINA DE ILUMINACI&Oacute;N","Reflexiona Sobre C&oacute;mo Usaste la Luz",
                para("En Fotograf&iacute;a 2, la iluminaci&oacute;n es lo que sube tu trabajo por encima de Fotograf&iacute;a 1. Tu PowerPoint tiene una p&aacute;gina <strong>Mi Iluminaci&oacute;n y Proceso</strong> solo para esto. &Uacute;sala para reflexionar sobre c&oacute;mo trajiste luz a tus capturas.")
                + bullets([
                    ("Qu&eacute; usaste:","&iquest;qu&eacute; luces usaste: un reflector, el estrobo Godox AD200 Pro II, el panel Smallrig 25W RGB, o una combinaci&oacute;n?"),
                    ("C&oacute;mo le diste forma:","&iquest;d&oacute;nde colocaste tu luz y c&oacute;mo le diste forma en cada imagen?"),
                    ("Por qu&eacute; importa:","&iquest;c&oacute;mo hizo m&aacute;s fuertes tus im&aacute;genes iluminarlas a prop&oacute;sito, en vez de solo con luz natural?"),
                ])
                + note("Este es tu nivel de Fotograf&iacute;a 2. Fotograf&iacute;a 1 trabaja con la luz que ya hay. T&uacute; creas y das forma a tu propia luz, y tu reflexi&oacute;n debe mostrar que lo hiciste."))
        es+=card("PRESENTA A LA CLASE","Comparte Tu Ensayo Fotogr&aacute;fico en Voz Alta",
            para("Presenta tu ensayo fotogr&aacute;fico a la clase. Que sea corto y claro, como <strong>2 a 3 minutos</strong>.")
            + bullets(present_es)
            + note("Habla con claridad y mira a tus compa&ntilde;eros. T&uacute; conoces a esta persona y esta historia mejor que nadie en el sal&oacute;n."))
        es+=card("REFLEXI&Oacute;N &middot; P&Aacute;GINA FINAL","Termina con una Reflexi&oacute;n Honesta",
            para("Tu &uacute;ltima p&aacute;gina es tu <strong>reflexi&oacute;n</strong>. Responde estas en unas cuantas oraciones honestas:")
            + bullets([
                ("Qui&eacute;n es:","&iquest;qui&eacute;n es tu persona importante y c&oacute;mo es parte de tu vida ahora mismo?"),
                ("Por qu&eacute; la elegiste:","&iquest;por qu&eacute; elegiste a esta persona para tu ensayo fotogr&aacute;fico?"),
                ("Qu&eacute; quieres que sientan:","&iquest;qu&eacute; quieres que la gente sienta sobre ella cuando vea tus tres fotos?"),
            ]))
        es+=next_up("LO LOGRASTE &middot; PROYECTO COMPLETO","Honraste a alguien que importa, contaste su historia en tres fotos y la compartiste. Eso es lo que hacen los fot&oacute;grafos de verdad.")

        stepnav=f'<a href="{S6}" class="silva-step-btn">&#8592; Step 06</a>'
        bottom=f'<div class="silva-bottom-nav"><a href="{S6}" class="silva-bottom-btn">&#8592; Step 06</a><span></span></div>'
        return wrap_page(f"Step 7: Present and Reflect | The Important Person Project | {CL_EN} | PVHS", nav("Step 07",dots_for(6),stepnav), top_wrap(en,es), bottom)

    for fname,gen in [(OVER,overview),(S2,step02),(S3,step03),(S4,step04),(S5,step05),(S6,step06),(S7,step07)]:
        html=ent(gen())
        ban_check(html, fname)
        open(os.path.join(ROOT,"curriculum/shared",fname),"w",encoding="utf-8").write(html)
        print("wrote", fname, len(html), "bytes")

for course in ("photo1","photo2"):
    print(f"--- {course} ---")
    build(course)
