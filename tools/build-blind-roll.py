#!/usr/bin/env python3
# Build the BLIND ROLL module (Photography 2A only, Period 4). Council Log (see the Blind Roll entry).
# A film-style photo walk on a digital camera: the rear screen is taped shut, students work only
# through the viewfinder and the light meter, in Manual mode, RAW. A dice game in the student
# equipment store picks 3 concepts (8 frames each, 24 total). Partners share one camera kit: one
# partner captures on Day 1, they switch on Day 2. Final 6 are edited with ONE of 3 film presets Mr. Silva curated (Blind Roll Film, Leica Kodachrome, Fuji Light and Airy).
# Pages: Step 01 Overview (ungraded, dice game link + downloads) + Step 02 Capture & Contact +
# Step 03 Cull & Edit + Step 04 Reflection (each graded). Regular framework format (Mr. Silva,
# 2026-12-08): RAW only, no JPEG workflow, no due-date calendar (due dates flex).
# Dark teal angular framework, bilingual EN/ES, 5th-grade. Camera-kit module: no own-device note.
import os, re
from silva_framework import *

ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
AREA="Photography Folder"
MOD="14"; LABEL="Photography 2A"; PREFIX="photo2"
STORE=f"{SITE}/reserve.html"
ZIP_EN=f"{SITE}/assets/templates/blind-roll/Blind-Roll-Project-Folder-EN.zip?v=3"
ZIP_ES=f"{SITE}/assets/templates/blind-roll/Blind-Roll-Project-Folder-ES.zip?v=3"

# Image slots stay OFF until the V.E.R.A. images are placed. A missing image renders nothing.
HERO=f"{SITE}/assets/images/blind-roll/blind-roll-hero-v1.jpg"
HAVE_HERO=True
IMG=f"{SITE}/assets/images/blind-roll"
S2_FLOAT=f"{IMG}/blind-roll-step02-float-v2.jpg"
FILM_ROLL=f"{IMG}/blind-roll-film-roll-v1.png"
def film_roll(alt):
    # Cutout object (transparent PNG): no teal frame, sized small and centered in the float column.
    return ('<!--FLOAT-->'
      f'<img src="{FILM_ROLL}" alt="{alt}" style="display:block;width:100%;max-width:240px;height:auto;margin:0 auto;" />'
      '<!--/FLOAT-->')
S3_FLOAT=f"{IMG}/blind-roll-step03-float-v1.jpg"
S4_FLOAT=f"{IMG}/blind-roll-step04-float-v1.jpg"
HAVE_DOWNLOADS=True

OVER=f"{PREFIX}-blind-roll-overview.html"
S2=f"{PREFIX}-blind-roll-step02-capture-contact.html"
S3=f"{PREFIX}-blind-roll-step03-cull-edit.html"
S4=f"{PREFIX}-blind-roll-step04-reflection.html"
PAGES=[OVER,S2,S3,S4]

STANDARDS=[
  {"code":"MA:Cr1.1","en_tier":"Media Arts","es_tier":"Artes Medi&aacute;ticas",
   "en_title":"Generate &amp; Conceptualize","es_title":"Genera y Conceptualiza",
   "en_desc":"You plan each frame for the three concepts the dice gave you, before you press the shutter.",
   "es_desc":"Planeas cada foto para los tres conceptos que te dieron los dados, antes de presionar el obturador."},
  {"code":"MA:Pr5.1","en_tier":"Media Arts","es_tier":"Artes Medi&aacute;ticas",
   "en_title":"Develop &amp; Refine Techniques","es_title":"Desarrolla y Refina T&eacute;cnicas",
   "en_desc":"You work in Manual mode with only the viewfinder and the light meter, like a film photographer.",
   "es_desc":"Trabajas en modo Manual solo con el visor y el medidor de luz, como un fot&oacute;grafo de pel&iacute;cula."},
  {"code":"MA:Re7.1","en_tier":"Media Arts","es_tier":"Artes Medi&aacute;ticas",
   "en_title":"Perceive &amp; Analyze","es_title":"Percibe y Analiza",
   "en_desc":"You look at your 24 frames for the first time and judge what worked and why.",
   "es_desc":"Miras tus 24 fotos por primera vez y decides qu&eacute; funcion&oacute; y por qu&eacute;."},
  {"code":"AME.A4.0","en_tier":"CTE","es_tier":"CTE",
   "en_title":"Analyze &amp; Problem-Solve","es_title":"Analiza y Resuelve Problemas",
   "en_desc":"You solve exposure problems in the moment, with no screen and no second chance.",
   "es_desc":"Resuelves problemas de exposici&oacute;n en el momento, sin pantalla y sin segunda oportunidad."},
]

VOCAB_EN=[
  ("Analog","Photography made with film and chemistry instead of a digital sensor. You cannot see the photo until the film is developed."),
  ("Roll of Film","A strip of film that holds a set number of photos, often 24 or 36. Every frame counts, because you cannot delete."),
  ("Film Grain","The tiny specks you see in a film photo. Many photographers add grain to digital photos to give them a film look."),
  ("Light Meter","The scale in the camera that shows if your photo is too dark, too bright, or balanced."),
  ("Overexpose","Make a photo brighter than normal on purpose, for a light, airy look."),
  ("Underexpose","Make a photo darker than normal on purpose, to keep a bright sky or make deep shadows."),
]
VOCAB_ES=[
  ("Analog (Anal&oacute;gico)","Fotograf&iacute;a hecha con pel&iacute;cula y qu&iacute;micos en vez de un sensor digital. No puedes ver la foto hasta que se revela la pel&iacute;cula."),
  ("Roll of Film (Rollo de Pel&iacute;cula)","Una tira de pel&iacute;cula que guarda un n&uacute;mero fijo de fotos, muchas veces 24 o 36. Cada foto cuenta, porque no puedes borrar."),
  ("Film Grain (Grano de Pel&iacute;cula)","Los puntitos que ves en una foto de pel&iacute;cula. Muchos fot&oacute;grafos le agregan grano a sus fotos digitales para darles un look de pel&iacute;cula."),
  ("Light Meter (Medidor de Luz)","La escala en la c&aacute;mara que muestra si tu foto est&aacute; muy oscura, muy clara o equilibrada."),
  ("Overexpose (Sobreexponer)","Hacer una foto m&aacute;s clara de lo normal a prop&oacute;sito, para un look suave y luminoso."),
  ("Underexpose (Subexponer)","Hacer una foto m&aacute;s oscura de lo normal a prop&oacute;sito, para guardar un cielo brillante o hacer sombras profundas."),
]

def film_strip(es):
    # Analog accent: a 35mm strip with sprocket holes and 24 numbered frames (one roll). Angular
    # (zero radius), inline styles only. Wraps to more rows on narrow screens.
    holes='<div style="display:flex;justify-content:space-between;padding:0 4px;">' + ''.join(
        '<span style="display:inline-block;width:7px;height:6px;background:rgba(255,255,255,0.78);"></span>' for _ in range(24)) + '</div>'
    frames=''.join(
        f'<div style="flex:1 1 34px;min-width:34px;height:34px;margin:2px;background:linear-gradient(135deg,#1b2626 0%,#0a1111 100%);border:1px solid rgba(128,224,224,0.25);display:flex;align-items:flex-end;justify-content:flex-start;padding:2px 3px;box-sizing:border-box;">'
        f'<span style="font-size:7.5pt;color:#80e0e0;letter-spacing:0.04em;"><strong>{n}</strong></span></div>' for n in range(1,25))
    cap=("Un rollo, 24 fotos. Sin pantalla, sin volver a mirar." if es else "One roll, 24 frames. No screen, no second look.")
    return ('<div style="background:#050707;border:1px solid rgba(0,184,184,0.30);padding:6px 4px;margin:6px 0 10px;">'
      + holes + f'<div style="display:flex;flex-wrap:wrap;margin:5px 0;">{frames}</div>' + holes + '</div>'
      + f'<div style="font-size:10.5pt;color:#80e0e0;text-align:center;letter-spacing:0.14em;text-transform:uppercase;margin-bottom:14px;"><strong>{cap}</strong></div>')

def camera_card(es):
    # Red camera-settings section. RAW lives ONLY here. Canon EOS R50 terms from the
    # Advanced User Guide: Mode dial, Main Dial, ISO speed setting button, the lens control ring
    # (set to aperture by Mr. Silva), shutter button halfway, exposure level indicator, viewfinder.
    red="#f90101"
    if es:
        title="Ajustes de C&aacute;mara"
        rows=[("Modo","M (Manual)"),("Calidad de imagen","RAW"),("Pantalla","Cerrada y con cinta. Usa solo el visor."),
              ("Revisi&oacute;n de imagen","Apagada"),("Simulaci&oacute;n de exposici&oacute;n","Apagada")]
        lead="Mr. Silva prepara cada c&aacute;mara antes de la caminata. Tu c&aacute;mara funciona como una c&aacute;mara de pel&iacute;cula: solo tienes el visor y el medidor de luz. Usas tres controles."
        ctrl=[("Velocidad de obturaci&oacute;n:","gira el <strong>dial principal</strong> (el dial de arriba, junto al bot&oacute;n del obturador)."),
              ("Apertura:","gira el <strong>anillo de control</strong> en el frente de tu lente."),
              ("ISO:","presiona el <strong>bot&oacute;n ISO</strong> arriba de la c&aacute;mara, luego gira el dial principal."),
              ("Lee el medidor:","presiona el bot&oacute;n del obturador hasta la mitad. Mira el <strong>indicador de nivel de exposici&oacute;n</strong> abajo en el visor.")]
        tail="Empieza con los ajustes de tu Lista de Capturas. Luego mira el medidor y ajusta."
    else:
        title="Camera Settings"
        rows=[("Mode","M (Manual)"),("Image Quality","RAW"),("Screen","Closed and taped. Use only the viewfinder."),
              ("Image Review","Off"),("Exposure Simulation","Off")]
        lead="Mr. Silva sets up every camera before the walk. Your camera works like a film camera: all you have is the viewfinder and the light meter. You use three controls."
        ctrl=[("Shutter speed:","turn the <strong>Main Dial</strong> (the dial on top, next to the shutter button)."),
              ("Aperture:","turn the <strong>control ring</strong> on the front of your lens."),
              ("ISO:","press the <strong>ISO button</strong> on top of the camera, then turn the Main Dial."),
              ("Read the meter:","press the shutter button halfway. Watch the <strong>exposure level indicator</strong> at the bottom of the viewfinder.")]
        tail="Start with the settings on your Capture List. Then read the meter and adjust."
    td=f'border:1px solid rgba(249,1,1,0.35);padding:9px 12px;font-size:12.5pt;color:rgba(255,255,255,0.92);background:rgba(0,0,0,0.45);'
    table=('<table style="width:100%;border-collapse:collapse;table-layout:fixed;margin-bottom:16px;"><tbody>'
      + ''.join(f'<tr><td style="{td}width:42%;color:#ff8f8f;"><strong>{a}</strong></td><td style="{td}"><strong>{b}</strong></td></tr>' for a,b in rows)
      + '</tbody></table>')
    return (f'<div style="background:linear-gradient(180deg,rgba(249,1,1,0.06) 0%,rgba(249,1,1,0.02) 100%);border:1px solid rgba(249,1,1,0.26);border-left:6px solid {red};padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      + section_header(CAMSET_ICON, title, "#f90101", "#ff8f8f")
      + f'<div style="margin-bottom:14px;line-height:1.7;"><span style="font-size:14pt;color:rgba(255,255,255,0.88);">{lead}</span></div>'
      + table + steps(ctrl, accent=red)
      + f'<div style="background:rgba(249,1,1,0.10);border:1px solid rgba(249,1,1,0.30);border-left:4px solid {red};padding:11px 14px;font-size:12pt;color:rgba(255,255,255,0.92);line-height:1.55;">{tail}</div></div>')

def nav(current,dots,stepnav):
    return ('      <div class="silva-breadcrumb">\n'
            '        <a href="/curriculum.html">Curriculum Catalog</a>\n'
            '        <span class="bc-sep">&rsaquo;</span>\n'
            f'        <a href="{OVER}" class="bc-hide-sm">Blind Roll</a>\n'
            '        <span class="bc-sep bc-hide-sm">&rsaquo;</span>\n'
            f'        <span class="bc-current">{current}</span>\n'
            '      </div>\n'
            '      <div class="silva-nav-spacer"></div>\n'
            f'      <div class="silva-dots" aria-label="Module progress">{dots}</div>\n'
            f'      <div class="silva-step-nav">{stepnav}</div>')

def dots_for(active):
    r=""
    for i,h in enumerate(PAGES):
        r+=dot("" if i==active else h, str(i+1), f"Step {i+1:02d}", i==active, module=False)
    return r

def page_nav(i):
    prev_=PAGES[i-1] if i>0 else None; next_=PAGES[i+1] if i<len(PAGES)-1 else None
    sn=(f'<a href="{prev_}" class="silva-step-btn">&#8592; Step {i:02d}</a> ' if prev_ else '')+(f'<a href="{next_}" class="silva-step-btn">Step {i+2:02d} &#8594;</a>' if next_ else '')
    bn=('<div class="silva-bottom-nav">'+(f'<a href="{prev_}" class="silva-bottom-btn">&#8592; Step {i:02d}</a>' if prev_ else '<span></span>')
        +(f'<a href="{next_}" class="silva-bottom-btn">Step {i+2:02d} &#8594;</a>' if next_ else '<span></span>')+'</div>')
    return nav(f"Step {i+1:02d}",dots_for(i),sn.strip()), bn

def store_button(es):
    return dl_link(STORE, "Abre el Juego de Dados" if es else "Open the Dice Game", download=False)

def downloads_block(es):
    if es:
        heading="Descarga Tus Archivos"
        lead=("Descarga la carpeta del proyecto Blind Roll. Adentro tienes una carpeta <strong>RAW Images</strong>, los <strong>3 presets de pel&iacute;cula</strong> que eligi&oacute; Mr. Silva para Lightroom Classic y tu documento de <strong>reflexi&oacute;n</strong> de Pages.")
        btn=dl_link(ZIP_ES,"Carpeta del Proyecto Blind Roll (ZIP)",row=True)
    else:
        heading="Download Your Files"
        lead=("Download the Blind Roll project folder. Inside you have a <strong>RAW Images</strong> folder, the <strong>3 film presets</strong> Mr. Silva curated for Lightroom Classic, and your Pages <strong>reflection</strong> document.")
        btn=dl_link(ZIP_EN,"Blind Roll Project Folder (ZIP)",row=True)
    return ('<div style="background:linear-gradient(180deg,rgba(255,107,26,0.12) 0%,rgba(255,107,26,0.03) 100%);border:1px solid rgba(255,107,26,0.30);border-left:6px solid #FF6B1A;padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      + section_header(DL_ICON, heading, "#FF6B1A", "#ffb27c") + para(lead)
      + f'<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:8px;">{btn}</div>'
      + folder_note(es, AREA) + '</div>')

def presets_card(es):
    # Mr. Silva's 3 curated film presets (2026-12-09). One look per roll, like real film.
    if es:
        return resources_card("Los 3 Presets de Pel&iacute;cula",
            para("Mr. Silva eligi&oacute; estos <strong>3 presets</strong> para que explores el look de pel&iacute;cula. Est&aacute;n en la carpeta <strong>Film Presets</strong> de tu proyecto.")
            + bullets([("Blind Roll Film:","sombras verde azulado y luces c&aacute;lidas, con colores de pel&iacute;cula Fuji."),
                       ("Leica Kodachrome:","rojos profundos, cielos azules y sombras oscuras, como la pel&iacute;cula Kodachrome."),
                       ("Fuji Light and Airy:","suave, claro y pastel, como pel&iacute;cula Fuji con mucha luz.")], accent="#8b5cf6")
            + note("Prueba los 3. Luego elige uno y &uacute;salo en tus 6 fotos, as&iacute; tu rollo se ve como una sola pel&iacute;cula."), True)
    return resources_card("The 3 Film Presets",
        para("Mr. Silva curated these <strong>3 presets</strong> for you to use and explore the film look. They are in the <strong>Film Presets</strong> folder in your project folder.")
        + bullets([("Blind Roll Film:","teal shadows and warm highlights, with Fuji film color."),
                   ("Leica Kodachrome:","deep reds, blue skies, and rich dark shadows, like Kodachrome film."),
                   ("Fuji Light and Airy:","soft, bright, and pastel, like Fuji film with lots of light.")], accent="#8b5cf6")
        + note("Try all 3. Then pick one and use it on all 6 photos, so your roll looks like one film."), False)

# ================= STEP 01: Overview (ungraded) =================
def overview():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 01","Tiro a Ciegas","24 fotos. Sin pantalla. Sin volver a mirar. Lee esta p&aacute;gina y ve al Paso 02.","#top","Back to English", HICON_PHOTO_WALK)
            h+=type_card("overview","Paso 01 &middot; Resumen","Trabaja Como un Fot&oacute;grafo de Pel&iacute;cula",
                para("Los fot&oacute;grafos que usaban pel&iacute;cula no pod&iacute;an ver sus fotos hasta despu&eacute;s. Ten&iacute;an que confiar en su medidor de luz, sus ajustes y su ojo. Esta semana vas a trabajar igual.")
                + para("Tiras los dados para sacar <strong>tres conceptos</strong>. Luego capturas <strong>24 fotos</strong> con la pantalla cerrada. Ves tus fotos por primera vez cuando las importas a Lightroom Classic.")
                + film_strip(True)
                + (framed(HERO,"Dos estudiantes miran la pantalla de la c&aacute;mara cubierta con cinta frente a la Academia de Artes de PV") if HAVE_HERO else ""))
            h+=card("LAS REGLAS / COMO UN ROLLO DE PEL&Iacute;CULA","Las Reglas",
                bullets([("24 fotos en total:","8 de cada uno de tus 3 conceptos."),
                         ("Sin pantalla:","sin ver fotos y sin borrar."),
                         ("Solo modo manual:","t&uacute; eliges cada ajuste."),
                         ("Conf&iacute;a en el medidor:","usa el medidor de luz en el visor.")]))
            h+=card("PRIMERO / EL JUEGO DE DADOS","Tira los Dados",
                para("Si no has jugado el juego de dados, hazlo primero. Los dados te dicen qu&eacute; <strong>tres conceptos</strong> vas a fotografiar. Luego sales a la caminata con tu compa&ntilde;ero.")
                + steps([("Abre la tienda:","toca el bot&oacute;n de abajo y entra con tu n&uacute;mero de estudiante."),
                         ("Toca tu perfil:","arriba a la derecha, luego toca <strong>Tiro a Ciegas</strong>."),
                         ("Tira 3 veces:","mant&eacute;n presionado para agitar el dado, suelta para lanzarlo. Tienes 1 segunda oportunidad."),
                         ("Guarda tu lista:","toca <strong>Guardar en Fotos</strong> para guardar tu Lista de Capturas.")])
                + store_button(True))
            if HAVE_DOWNLOADS: h+=downloads_block(True)
            h+=presets_card(True)
            h+=card("C&Oacute;MO FUNCIONA / TU PLAN","De los Dados a Tus 6 Finales",
                para("Ahora est&aacute;s en el Paso 01. Trabajas en pareja con <strong>una c&aacute;mara</strong>. Un compa&ntilde;ero captura el primer d&iacute;a y cambian al d&iacute;a siguiente.")
                + bullets([("Paso 02 &middot; Captura y Contacto:","captura tus 24 fotos y arma tu hoja de contacto 12-Up."),
                           ("Paso 03 &middot; Selecci&oacute;n y Edici&oacute;n:","edita tus 6 mejores con uno de los 3 presets de pel&iacute;cula."),
                           ("Paso 04 &middot; Reflexi&oacute;n:","cuenta c&oacute;mo te fue sin pantalla.")]))
            h+=standards_box(True, STANDARDS)
            h+=resources_card("Palabras Clave", vocab_grid("Conoce Estas Palabras",
                "Estas palabras clave son importantes para este proyecto. Toca cada una para ver qu&eacute; significa.", VOCAB_ES, es=True), True)
            h+=next_up("SIGUIENTE &middot; PASO 02 - Captura y Contacto","Prepara tu c&aacute;mara como una c&aacute;mara de pel&iacute;cula, sal a la caminata y arma tu hoja de contacto 12-Up.")
        else:
            h=banner(f"Module {MOD} &bull; Step 01","Blind Roll","24 frames. No screen. No second look. Read this page, then go to Step 02.","#espanol","Clic para Espa&ntilde;ol", HICON_PHOTO_WALK)
            h+=type_card("overview","Step 01 &middot; Overview","Work Like a Film Photographer",
                para("Photographers who used film could not see their photos until later. They had to trust their light meter, their settings, and their eye. This week, you work the same way.")
                + para("You roll the dice to get <strong>three concepts</strong>. Then you capture <strong>24 frames</strong> with your screen closed. You see your photos for the first time when you import them into Lightroom Classic.")
                + film_strip(False)
                + (framed(HERO,"Two students look at a camera screen covered with masking tape in front of the PV Academy of Arts") if HAVE_HERO else ""))
            h+=card("THE RULES / LIKE A ROLL OF FILM","The Rules",
                bullets([("24 frames total:","8 for each of your 3 concepts."),
                         ("No screen:","no playback and no deleting."),
                         ("Manual mode only:","you choose every setting."),
                         ("Trust the meter:","use the light meter in the viewfinder.")]))
            h+=card("FIRST / THE DICE GAME","Roll the Dice",
                para("If you have not played the dice game, do it first. The dice tell you which <strong>three concepts</strong> you photograph. Then you go on the photo walk with your partner.")
                + steps([("Open the store:","tap the button below and sign in with your student number."),
                         ("Tap your profile:","top right, then tap <strong>Blind Roll</strong>."),
                         ("Roll 3 times:","hold to shake the die, let go to throw it. You get 1 second chance."),
                         ("Save your list:","tap <strong>Save to Photos</strong> to keep your Capture List.")])
                + store_button(False))
            if HAVE_DOWNLOADS: h+=downloads_block(False)
            h+=presets_card(False)
            h+=card("HOW THIS WORKS / YOUR PLAN","From the Dice to Your Final 6",
                para("You are on Step 01 now. You work with a partner and <strong>one camera</strong>. One partner captures on the first day, and you switch the next day.")
                + bullets([("Step 02 &middot; Capture &amp; Contact:","capture your 24 frames and build your 12-Up contact sheet."),
                           ("Step 03 &middot; Cull &amp; Edit:","edit your best 6 with one of the 3 film presets."),
                           ("Step 04 &middot; Reflection:","tell how it went with no screen.")]))
            h+=standards_box(False, STANDARDS)
            h+=resources_card("Key Words", vocab_grid("Know These Words",
                "These key words are important for this project. Tap each one to see what it means.", VOCAB_EN, es=False), False)
            h+=next_up("UP NEXT &middot; STEP 02 - Capture &amp; Contact","Set up your camera like a film camera, go on the walk, and build your 12-Up contact sheet.")
        return h
    n,b=page_nav(0)
    return wrap_page(f"Blind Roll: Start Here | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 02: Capture & Contact =================
def step02():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 02","Captura y Contacto","Captura tus 24 fotos solo con el visor, luego arma tu hoja de contacto 12-Up.","#top","Back to English", HICON_PHOTO_WALK)
            h+=type_card("photo-walk","Paso 02 &middot; Captura","Tu C&aacute;mara Es Ahora una C&aacute;mara de Pel&iacute;cula",
                film_roll("Un rollo de pel&iacute;cula de 35 mm con 24 exposiciones")
                + para("La pantalla de tu c&aacute;mara est&aacute; cerrada con cinta. Desde ahora, solo tienes el <strong>visor</strong> y tu <strong>medidor de luz</strong>.")
                + para("Trabajas en pareja con <strong>una c&aacute;mara</strong>. Un compa&ntilde;ero captura hoy. Ma&ntilde;ana cambian. El compa&ntilde;ero que no captura ayuda: lee la Lista de Capturas y cuenta las fotos."))
            h+=deliverables_box(True,[("Hoja de contacto 12-Up:","tus 24 fotos sin editar, en JPG de alta resoluci&oacute;n (24 fotos llenan 2 p&aacute;ginas).")],files=2)
            h+=camera_card(True)
            h+=card("LEE EL MEDIDOR / SOBRE O BAJO A PROP&Oacute;SITO","El Medidor de Luz",
                para("El medidor es la escala abajo en tu visor. La marca del centro (<strong>0</strong>) es una exposici&oacute;n normal.")
                + bullets([("M&aacute;s claro (+):","para un look suave y luminoso."),
                           ("M&aacute;s oscuro (-):","para guardar un cielo brillante o hacer sombras profundas.")])
                + note("T&uacute; decides en el momento si subes o bajas a prop&oacute;sito."))
            h+=card("LA CAMINATA / 24 FOTOS","Sal a Capturar",
                bullets([("8 fotos de cada concepto:","24 en total."),
                         ("Planea cada foto:","no hay segunda mirada.")]))
            h+=card("DESCARGA / SIN MIRAR","Descarga Tus Fotos",
                steps([("Copia solo tus 24 fotos:","conecta la tarjeta y copia tus archivos RAW."),
                       ("Gu&aacute;rdalas:","en la carpeta <strong>RAW Images</strong> de tu carpeta del proyecto.")]))
            h+=card("HOJA 12-UP / TU PRIMERA MIRADA","Arma Tu Hoja de Contacto 12-Up",
                float_right(S2_FLOAT,"Un estudiante revisa sus fotos en Lightroom Classic en una iMac del laboratorio","Tu primera mirada pasa en Lightroom.")
                + steps([("Importa tus 24 fotos:","a Lightroom Classic. Esta es tu primera mirada. Sin borrar."),
                       ("Elige el ajuste 12-Up:","en el m&oacute;dulo Print, en tus User Templates."),
                       ("Imprime a archivo:","haz clic en <strong>Print to File</strong>. Sale un JPG de alta resoluci&oacute;n."),
                       ("S&uacute;bela:","a esta tarea de Canvas.")])
                + cs_note_12up(True))
            h+=next_up("SIGUIENTE &middot; PASO 03 - Selecci&oacute;n y Edici&oacute;n","Selecciona tus 6 mejores fotos y ed&iacute;talas con un preset de pel&iacute;cula.")
        else:
            h=banner(f"Module {MOD} &bull; Step 02","Capture &amp; Contact","Capture your 24 frames with only the viewfinder, then build your 12-Up contact sheet.","#espanol","Clic para Espa&ntilde;ol", HICON_PHOTO_WALK)
            h+=type_card("photo-walk","Step 02 &middot; Capture","Your Camera Is Now a Film Camera",
                film_roll("A 35mm roll of film with 24 exposures")
                + para("Your camera screen is closed and taped. From now on, all you have is the <strong>viewfinder</strong> and your <strong>light meter</strong>.")
                + para("You work with a partner and <strong>one camera</strong>. One partner captures today. You switch tomorrow. The partner who is not capturing helps: read the Capture List and count the frames."))
            h+=deliverables_box(False,[("12-Up contact sheet:","your 24 unedited frames, as high-resolution JPGs (24 frames fill 2 pages).")],files=2)
            h+=camera_card(False)
            h+=card("READ THE METER / OVER OR UNDER ON PURPOSE","The Light Meter",
                para("The meter is the scale at the bottom of your viewfinder. The mark in the middle (<strong>0</strong>) is a normal exposure.")
                + bullets([("Go brighter (+):","for a light, airy look."),
                           ("Go darker (-):","to keep a bright sky or make deep shadows.")])
                + note("You choose, in the moment, to go over or under on purpose."))
            h+=card("THE WALK / 24 FRAMES","Go Capture",
                bullets([("8 frames for each concept:","24 total."),
                         ("Plan each frame:","there is no second look.")]))
            h+=card("OFFLOAD / NO PEEKING","Offload Your Frames",
                steps([("Copy only your 24 frames:","connect the card and copy your RAW files."),
                       ("Save them:","in the <strong>RAW Images</strong> folder in your project folder.")]))
            h+=card("12-UP / YOUR FIRST LOOK","Build Your 12-Up Contact Sheet",
                float_right(S2_FLOAT,"A student looks through his frames in Lightroom Classic on an iMac in the lab","Your first look happens in Lightroom.")
                + steps([("Import your 24 frames:","into Lightroom Classic. This is your first look. No deleting."),
                       ("Choose the 12-Up preset:","in the Print module, under your User Templates."),
                       ("Print to file:","click <strong>Print to File</strong>. You get a high-resolution JPG."),
                       ("Upload it:","to this Canvas assignment.")])
                + cs_note_12up(False))
            h+=next_up("UP NEXT &middot; STEP 03 - Cull &amp; Edit","Select your 6 strongest frames and edit them with a film preset.")
        return h
    n,b=page_nav(1)
    return wrap_page(f"Step 2: Capture and Contact | Blind Roll | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 03: Cull & Edit =================
def step03():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 03","Selecci&oacute;n y Edici&oacute;n","Selecciona tus 6 mejores fotos y ed&iacute;talas con un preset de pel&iacute;cula.","#top","Back to English", HICON_DESIGN)
            h+=type_card("edit","Paso 03 &middot; Edita","Dale un Look de Pel&iacute;cula",
                float_right(S3_FLOAT,"Manos de un estudiante editando una foto de la Academia de Artes de PV en Lightroom Classic","Elige un preset, luego ajusta un poco.")
                + para("Selecciona tus <strong>6 mejores</strong> fotos y ed&iacute;talas desde RAW con <strong>uno de los 3 presets de pel&iacute;cula</strong>. Est&aacute;n en tu carpeta del proyecto."))
            h+=deliverables_box(True,[("6 fotos editadas:","cada una exportada como JPG de alta resoluci&oacute;n."),
                                      ("1 hoja de contacto 6-Up:","JPG de alta resoluci&oacute;n, con tus 6 fotos finales.")],files=7)
            h+=presets_card(True)
            h+=card("EDITA / SIMPLE","Cuatro Pasos",
                steps([("Instala los presets:","en el m&oacute;dulo Develop, haz clic en <strong>+</strong> junto a Presets y elige <strong>Import Presets</strong>. Elige los 3 archivos .xmp de tu carpeta <strong>Film Presets</strong>."),
                       ("Elige uno:","pru&eacute;balos en el grupo <strong>Blind Roll</strong>. Luego aplica el mismo preset en tus 6 fotos."),
                       ("Ajusta un poco:","exposici&oacute;n y recorte, nada m&aacute;s."),
                       ("Exporta:","tus 6 fotos como JPG. Luego haz tu hoja 6-Up con <strong>Print to File</strong>.")])
                + cs_note_6up(True))
            h+=next_up("SIGUIENTE &middot; PASO 04 - Reflexi&oacute;n","Cuenta c&oacute;mo te fue trabajar sin pantalla.")
        else:
            h=banner(f"Module {MOD} &bull; Step 03","Cull &amp; Edit","Select your 6 strongest frames and edit them with a film preset.","#espanol","Clic para Espa&ntilde;ol", HICON_DESIGN)
            h+=type_card("edit","Step 03 &middot; Edit","Give It a Film Look",
                float_right(S3_FLOAT,"A student's hands editing a photo of the PV Academy of Arts in Lightroom Classic","Pick a preset, then adjust a little.")
                + para("Select your <strong>6 strongest</strong> frames and edit them from RAW with <strong>one of the 3 film presets</strong>. They are in your project folder."))
            h+=deliverables_box(False,[("6 edited photos:","each one exported as a high-resolution JPG."),
                                       ("1 contact sheet (6-Up):","high-resolution JPG, showing your final 6.")],files=7)
            h+=presets_card(False)
            h+=card("EDIT / KEEP IT SIMPLE","Four Moves",
                steps([("Install the presets:","in the Develop module, click <strong>+</strong> next to Presets and choose <strong>Import Presets</strong>. Pick the 3 .xmp files in your <strong>Film Presets</strong> folder."),
                       ("Pick one:","try them in the <strong>Blind Roll</strong> group. Then apply the same preset to all 6 photos."),
                       ("Adjust a little:","exposure and crop, nothing more."),
                       ("Export:","your 6 photos as JPGs. Then make your 6-Up with <strong>Print to File</strong>.")])
                + cs_note_6up(False))
            h+=next_up("UP NEXT &middot; STEP 04 - Reflection","Tell how it went working with no screen.")
        return h
    n,b=page_nav(2)
    return wrap_page(f"Step 3: Cull and Edit | Blind Roll | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 04: Reflection =================
def step04():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 04","Reflexi&oacute;n","Cuenta c&oacute;mo te fue trabajar sin pantalla.","#top","Back to English", HICON_REFLECT)
            h+=type_card("reflection","Paso 04 &middot; Reflexiona","Completa la Reflexi&oacute;n",
                float_right(S4_FLOAT,"Un estudiante escribe su reflexi&oacute;n en su iPad con teclado en una mesa del campus","Escribe tu reflexi&oacute;n en tu iPad.")
                + para("Abre el documento de reflexi&oacute;n en <strong>Pages</strong>. Est&aacute; en tu carpeta del proyecto. Escribe en oraciones completas y s&eacute; honesto.")
                + bullets([("Sin pantalla:","&iquest;c&oacute;mo se sinti&oacute; trabajar solo con el visor?"),
                           ("El medidor:","&iquest;cu&aacute;ndo subiste o bajaste la exposici&oacute;n a prop&oacute;sito?"),
                           ("Tu primera mirada:","&iquest;qu&eacute; te sorprendi&oacute; al ver tus fotos?")]))
            h+=deliverables_box(True,[("1 reflexi&oacute;n:","tu documento de Pages (.pages) completado.")])
            h+=next_up("M&Oacute;DULO COMPLETO","Buen trabajo. Trabajaste como un fot&oacute;grafo de pel&iacute;cula: planeaste cada foto, confiaste en tu medidor y esperaste para verlas.")
        else:
            h=banner(f"Module {MOD} &bull; Step 04","Reflection","Tell how it went working with no screen.","#espanol","Clic para Espa&ntilde;ol", HICON_REFLECT)
            h+=type_card("reflection","Step 04 &middot; Reflect","Complete the Reflection",
                float_right(S4_FLOAT,"A student types his reflection on his iPad keyboard case at a campus table","Type your reflection on your iPad.")
                + para("Open the reflection document in <strong>Pages</strong>. It is in your project folder. Write in full sentences and be honest.")
                + bullets([("No screen:","how did it feel to work with only the viewfinder?"),
                           ("The meter:","when did you go brighter or darker on purpose?"),
                           ("Your first look:","what surprised you when you saw your photos?")]))
            h+=deliverables_box(False,[("1 reflection:","your completed Pages document (.pages).")])
            h+=next_up("MODULE COMPLETE","Great work. You worked like a film photographer: you planned every frame, trusted your meter, and waited to see them.")
        return h
    n,b=page_nav(3)
    return wrap_page(f"Step 4: Reflection | Blind Roll | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

for fname,gen in zip(PAGES,[overview,step02,step03,step04]):
    html=ent(gen())
    ban_check(html, fname)
    assert "—" not in html and "&mdash;" not in html, "em dash in "+fname
    assert "–" not in html and "&ndash;" not in html, "en dash in "+fname
    open(os.path.join(ROOT,"curriculum/shared",fname),"w",encoding="utf-8").write(html)
    print("wrote", fname, len(html), "bytes")
