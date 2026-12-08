#!/usr/bin/env python3
# Build the BLIND ROLL module (Photography 2A only, Period 4). Council Log (see the Blind Roll entry).
# A film-style photo walk on a digital camera: the rear screen is taped shut, students work only
# through the viewfinder and the light meter, in Manual mode, RAW + JPEG. A dice game in the student
# equipment store picks 3 concepts (8 frames each, 24 total). Partners share one camera kit: one
# partner captures on Day 1, they switch on Day 2. Everything is due Friday. Friday is the Reveal
# (first look) and Guess the Spot. Final 6 are edited with ONE Fujifilm-inspired film preset.
# Pages: Step 01 Overview (ungraded) + Step 02 Roll the Dice + Step 03 Capture & Offload +
# Step 04 The Reveal + Step 05 Final 6 + Step 06 Reflection (each a graded Canvas assignment).
# Dark teal angular framework, bilingual EN/ES, 5th-grade. Camera-kit module: no own-device note.
import os, re
from silva_framework import *

ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
AREA="Photography Folder"
MOD="14"; LABEL="Photography 2A"; PREFIX="photo2"
DUE="2026-12-11"
STORE=f"{SITE}/reserve.html"
ZIP_EN=f"{SITE}/assets/templates/blind-roll/Blind-Roll-Project-Folder-EN.zip"
ZIP_ES=f"{SITE}/assets/templates/blind-roll/Blind-Roll-Project-Folder-ES.zip"

# Image slots stay OFF until the V.E.R.A. images are placed. A missing image renders nothing.
HERO=f"{SITE}/assets/images/blind-roll/blind-roll-hero-v1.jpg"
HAVE_HERO=False
HAVE_DOWNLOADS=True

OVER=f"{PREFIX}-blind-roll-overview.html"
S2=f"{PREFIX}-blind-roll-step02-roll-the-dice.html"
S3=f"{PREFIX}-blind-roll-step03-capture-offload.html"
S4=f"{PREFIX}-blind-roll-step04-the-reveal.html"
S5=f"{PREFIX}-blind-roll-step05-final-six.html"
S6=f"{PREFIX}-blind-roll-step06-reflection.html"
PAGES=[OVER,S2,S3,S4,S5,S6]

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

# The 9 concepts, by roll. Students see the names; the die numbers stay hidden on purpose.
ROLLS_EN=[
  ("Roll 1 &middot; Shutter:","Freeze It, Drag It, or Pan It."),
  ("Roll 2 &middot; Aperture and Light:","Melt the Background, Everything Sharp, or Find the Dark."),
  ("Roll 3 &middot; Composition:","Leading Lines, Frame in a Frame, or Negative Space."),
]
ROLLS_ES=[
  ("Tiro 1 &middot; Obturador:","Cong&eacute;lalo, Arr&aacute;stralo o Barrido."),
  ("Tiro 2 &middot; Apertura y luz:","Desvanece el Fondo, Todo N&iacute;tido o Encuentra la Sombra."),
  ("Tiro 3 &middot; Composici&oacute;n:","L&iacute;neas Gu&iacute;a, Marco dentro del Marco o Espacio Negativo."),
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
    # Red camera-settings section. RAW + JPEG lives ONLY here. Canon EOS R50 terms from the
    # Advanced User Guide: Mode dial, Main Dial, ISO speed setting button, the lens control ring
    # (set to aperture by Mr. Silva), shutter button halfway, exposure level indicator, viewfinder.
    red="#f90101"
    if es:
        title="Ajustes de C&aacute;mara"
        rows=[("Modo","M (Manual)"),("Calidad de imagen","RAW + JPEG"),("Pantalla","Cerrada y con cinta. Usa solo el visor."),
              ("Revisi&oacute;n de imagen","Apagada"),("Simulaci&oacute;n de exposici&oacute;n","Apagada")]
        lead="Mr. Silva prepara cada c&aacute;mara antes de la caminata. Tu c&aacute;mara funciona como una c&aacute;mara de pel&iacute;cula: solo tienes el visor y el medidor de luz. Usas tres controles."
        ctrl=[("Velocidad de obturaci&oacute;n:","gira el <strong>dial principal</strong> (el dial de arriba, junto al bot&oacute;n del obturador)."),
              ("Apertura:","gira el <strong>anillo de control</strong> en el frente de tu lente."),
              ("ISO:","presiona el <strong>bot&oacute;n ISO</strong> arriba de la c&aacute;mara, luego gira el dial principal."),
              ("Lee el medidor:","presiona el bot&oacute;n del obturador hasta la mitad. Mira el <strong>indicador de nivel de exposici&oacute;n</strong> abajo en el visor.")]
        tail="Empieza con los ajustes de tu Lista de Capturas. Luego mira el medidor y ajusta."
    else:
        title="Camera Settings"
        rows=[("Mode","M (Manual)"),("Image Quality","RAW + JPEG"),("Screen","Closed and taped. Use only the viewfinder."),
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

# ================= STEP 01: Overview (ungraded) =================
def overview():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 01","Tiro a Ciegas","24 fotos. Sin pantalla. Sin volver a mirar. Lee esta p&aacute;gina y ve al Paso 02.","#top","Back to English", HICON_PHOTO_WALK)
            h+=type_card("overview","Paso 01 &middot; Resumen","Trabaja Como un Fot&oacute;grafo de Pel&iacute;cula",
                para("Los fot&oacute;grafos que usaban pel&iacute;cula no pod&iacute;an ver sus fotos hasta despu&eacute;s. Ten&iacute;an que confiar en su medidor de luz, sus ajustes y su ojo. Esta semana vas a trabajar igual.")
                + para("Tiras los dados para sacar <strong>tres conceptos</strong>. Luego capturas <strong>24 fotos</strong> con la pantalla cerrada. Ves tus fotos por primera vez el d&iacute;a de la revelaci&oacute;n.")
                + film_strip(True)
                + (framed(HERO,"Estudiantes en una caminata de fotos con la c&aacute;mara pegada al ojo") if HAVE_HERO else ""))
            h+=card("LAS REGLAS / COMO UN ROLLO DE PEL&Iacute;CULA","Las Reglas",
                bullets([("24 fotos en total:","8 de cada uno de tus 3 conceptos."),
                         ("Sin pantalla:","sin ver fotos y sin borrar."),
                         ("Solo modo manual:","t&uacute; eliges cada ajuste."),
                         ("Conf&iacute;a en el medidor:","usa el medidor de luz en el visor.")]))
            h+=card("PRIMERO / EL JUEGO DE DADOS","&iquest;Ya Tiraste los Dados?",
                para("Si no has jugado el juego de dados, hazlo primero. Los dados te dicen qu&eacute; <strong>tres conceptos</strong> vas a fotografiar. Luego sales a la caminata con tu compa&ntilde;ero.")
                + store_button(True))
        else:
            h=banner(f"Module {MOD} &bull; Step 01","Blind Roll","24 frames. No screen. No second look. Read this page, then go to Step 02.","#espanol","Clic para Espa&ntilde;ol", HICON_PHOTO_WALK)
            h+=type_card("overview","Step 01 &middot; Overview","Work Like a Film Photographer",
                para("Photographers who used film could not see their photos until later. They had to trust their light meter, their settings, and their eye. This week, you work the same way.")
                + para("You roll the dice to get <strong>three concepts</strong>. Then you capture <strong>24 frames</strong> with your screen closed. You see your photos for the first time on reveal day.")
                + film_strip(False)
                + (framed(HERO,"Students on a photo walk with the camera up to their eye") if HAVE_HERO else ""))
            h+=card("THE RULES / LIKE A ROLL OF FILM","The Rules",
                bullets([("24 frames total:","8 for each of your 3 concepts."),
                         ("No screen:","no playback and no deleting."),
                         ("Manual mode only:","you choose every setting."),
                         ("Trust the meter:","use the light meter in the viewfinder.")]))
            h+=card("FIRST / THE DICE GAME","Did You Roll the Dice Yet?",
                para("If you have not played the dice game, do it first. The dice tell you which <strong>three concepts</strong> you photograph. Then you go on the photo walk with your partner.")
                + store_button(False))
        h+=due_calendar_card(DUE, es)
        if HAVE_DOWNLOADS: h+=downloads_block(es)
        if es:
            h+=card("C&Oacute;MO FUNCIONA / TU PLAN","De los Dados a Tus 6 Finales",
                para("Ahora est&aacute;s en el Paso 01. Trabajas en pareja con <strong>una c&aacute;mara</strong>. Un compa&ntilde;ero captura el primer d&iacute;a y cambian al d&iacute;a siguiente. Todo se entrega el <strong>viernes</strong>.")
                + bullets([("Paso 02 &middot; Tira los Dados:","juega el juego de dados y guarda tu Lista de Capturas."),
                           ("Paso 03 &middot; Captura y Descarga:","captura tus 24 fotos y desc&aacute;rgalas sin mirarlas."),
                           ("Paso 04 &middot; La Revelaci&oacute;n:","mira tus fotos por primera vez y juega Adivina el Lugar."),
                           ("Paso 05 &middot; Tus 6 Finales:","edita tus 6 mejores con el preset de pel&iacute;cula."),
                           ("Paso 06 &middot; Reflexi&oacute;n:","cuenta c&oacute;mo te fue sin pantalla.")]))
            h+=standards_box(True, STANDARDS)
            h+=resources_card("Palabras Clave", vocab_grid("Conoce Estas Palabras",
                "Estas palabras clave son importantes para este proyecto. Toca cada una para ver qu&eacute; significa.", VOCAB_ES, es=True), True)
            h+=next_up("SIGUIENTE &middot; PASO 02 - Tira los Dados","Juega el juego de dados para sacar tus tres conceptos y guarda tu Lista de Capturas.")
        else:
            h+=card("HOW THIS WORKS / YOUR PLAN","From the Dice to Your Final 6",
                para("You are on Step 01 now. You work with a partner and <strong>one camera</strong>. One partner captures on the first day, and you switch the next day. Everything is due <strong>Friday</strong>.")
                + bullets([("Step 02 &middot; Roll the Dice:","play the dice game and save your Capture List."),
                           ("Step 03 &middot; Capture &amp; Offload:","capture your 24 frames and offload them without looking."),
                           ("Step 04 &middot; The Reveal:","see your photos for the first time and play Guess the Spot."),
                           ("Step 05 &middot; Final 6:","edit your best 6 with the film preset."),
                           ("Step 06 &middot; Reflection:","tell how it went with no screen.")]))
            h+=standards_box(False, STANDARDS)
            h+=resources_card("Key Words", vocab_grid("Know These Words",
                "These key words are important for this project. Tap each one to see what it means.", VOCAB_EN, es=False), False)
            h+=next_up("UP NEXT &middot; STEP 02 - Roll the Dice","Play the dice game to get your three concepts, and save your Capture List.")
        return h
    n,b=page_nav(0)
    return wrap_page(f"Blind Roll: Start Here | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

def downloads_block(es):
    if es:
        heading="Descarga Tus Archivos"
        lead=("Descarga la carpeta del proyecto Blind Roll. Adentro tienes una carpeta <strong>JPG Images</strong>, una carpeta <strong>RAW Images</strong>, el <strong>preset de pel&iacute;cula</strong> para Lightroom Classic y tu documento de <strong>reflexi&oacute;n</strong> de Pages.")
        btn=dl_link(ZIP_ES,"Carpeta del Proyecto Blind Roll (ZIP)",row=True)
    else:
        heading="Download Your Files"
        lead=("Download the Blind Roll project folder. Inside you have a <strong>JPG Images</strong> folder, a <strong>RAW Images</strong> folder, the <strong>film preset</strong> for Lightroom Classic, and your Pages <strong>reflection</strong> document.")
        btn=dl_link(ZIP_EN,"Blind Roll Project Folder (ZIP)",row=True)
    return ('<div style="background:linear-gradient(180deg,rgba(255,107,26,0.12) 0%,rgba(255,107,26,0.03) 100%);border:1px solid rgba(255,107,26,0.30);border-left:6px solid #FF6B1A;padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      + section_header(DL_ICON, heading, "#FF6B1A", "#ffb27c") + para(lead)
      + f'<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:8px;">{btn}</div>'
      + folder_note(es, AREA) + '</div>')

# ================= STEP 02: Roll the Dice =================
def step02():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 02","Tira los Dados","Juega el juego de dados para sacar tus tres conceptos y guarda tu Lista de Capturas.","#top","Back to English", HICON_PHOTO_WALK)
            h+=type_card("photo-walk","Paso 02 &middot; Tira los Dados","Los Dados Eligen Tus Conceptos",
                para("Tus tres conceptos vienen de los dados. Cada tiro elige un concepto. Tienes <strong>3 tiros</strong> y <strong>1 segunda oportunidad</strong>. El servidor guarda cada tiro, as&iacute; que recargar la p&aacute;gina no lo cambia.")
                + para("Al terminar, recibes tu propia <strong>Lista de Capturas</strong> con ajustes y consejos para empezar."))
            h+=deliverables_box(True,[("1 captura de pantalla:","de tu Lista de Capturas terminada (JPG o PNG).")])
            h+=card("C&Oacute;MO JUGAR / PASO A PASO","Juega el Juego de Dados",
                steps([("Abre la tienda:","toca el bot&oacute;n de abajo."),
                       ("Entra:","usa tu n&uacute;mero de estudiante."),
                       ("Toca tu perfil:","arriba a la derecha."),
                       ("Toca Tiro a Ciegas.",""),
                       ("Lanza el dado:","mant&eacute;n presionado el bot&oacute;n para agitarlo. Su&eacute;ltalo para lanzarlo."),
                       ("Tira 3 veces:","Obturador, luego Apertura y luz, luego Composici&oacute;n."),
                       ("&iquest;No te gusta un tiro?","toca <strong>Usar segunda oportunidad</strong>. Solo tienes una, y el tiro nuevo reemplaza al anterior."),
                       ("Gu&aacute;rdala:","toca <strong>Guardar en Fotos</strong> para guardar tu Lista de Capturas.")])
                + store_button(True))
            h+=card("LOS CONCEPTOS / LO QUE PUEDES SACAR","Nueve Conceptos, Tres Tiros",
                para("Cada tiro elige uno de estos conceptos. No sabes cu&aacute;l te toca hasta que tiras.") + bullets(ROLLS_ES))
            h+=next_up("SIGUIENTE &middot; PASO 03 - Captura y Descarga","Prepara tu c&aacute;mara como una c&aacute;mara de pel&iacute;cula y sal a la caminata con tu compa&ntilde;ero.")
        else:
            h=banner(f"Module {MOD} &bull; Step 02","Roll the Dice","Play the dice game to get your three concepts, and save your Capture List.","#espanol","Clic para Espa&ntilde;ol", HICON_PHOTO_WALK)
            h+=type_card("photo-walk","Step 02 &middot; Roll the Dice","The Dice Pick Your Concepts",
                para("Your three concepts come from the dice. Each roll picks one concept. You get <strong>3 rolls</strong> and <strong>1 second chance</strong>. The server saves every roll, so refreshing the page will not change it.")
                + para("When you finish, you get your own <strong>Capture List</strong> with starting settings and tips."))
            h+=deliverables_box(False,[("1 screen capture:","of your finished Capture List (JPG or PNG).")])
            h+=card("HOW TO PLAY / STEP BY STEP","Play the Dice Game",
                steps([("Open the store:","tap the button below."),
                       ("Sign in:","use your student number."),
                       ("Tap your profile:","top right."),
                       ("Tap Blind Roll.",""),
                       ("Throw the die:","hold the button to shake it. Let go to throw it."),
                       ("Roll 3 times:","Shutter, then Aperture and Light, then Composition."),
                       ("Don&rsquo;t like a roll?","tap <strong>Use my second chance</strong>. You only get one, and the new roll replaces the old one."),
                       ("Save it:","tap <strong>Save to Photos</strong> to keep your Capture List.")])
                + store_button(False))
            h+=card("THE CONCEPTS / WHAT YOU CAN GET","Nine Concepts, Three Rolls",
                para("Each roll picks one of these concepts. You do not know which one you get until you roll.") + bullets(ROLLS_EN))
            h+=next_up("UP NEXT &middot; STEP 03 - Capture &amp; Offload","Set up your camera like a film camera and go on the walk with your partner.")
        return h
    n,b=page_nav(1)
    return wrap_page(f"Step 2: Roll the Dice | Blind Roll | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 03: Capture & Offload =================
def step03():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 03","Captura y Descarga","Captura tus 24 fotos solo con el visor, luego desc&aacute;rgalas sin mirarlas.","#top","Back to English", HICON_PHOTO_WALK)
            h+=type_card("photo-walk","Paso 03 &middot; Captura","Tu C&aacute;mara Es Ahora una C&aacute;mara de Pel&iacute;cula",
                para("La pantalla de tu c&aacute;mara est&aacute; cerrada con cinta. Desde ahora, solo tienes el <strong>visor</strong> y tu <strong>medidor de luz</strong>.")
                + para("Trabajas en pareja con <strong>una c&aacute;mara</strong>. Un compa&ntilde;ero captura hoy. Ma&ntilde;ana cambian. El compa&ntilde;ero que no captura ayuda: lee la Lista de Capturas, cuenta las fotos y anota d&oacute;nde se tom&oacute; cada una."))
            h+=deliverables_box(True,[("Hojas de contacto 12-Up:","de tus 24 fotos, en JPG de alta resoluci&oacute;n (2 p&aacute;ginas). Las haces despu&eacute;s de la revelaci&oacute;n. Se entregan el viernes.")],files=2)
            h+=camera_card(True)
            h+=card("LEE EL MEDIDOR / SOBRE O BAJO A PROP&Oacute;SITO","El Medidor de Luz",
                para("El medidor es la escala abajo en tu visor. La marca del centro (<strong>0</strong>) es una exposici&oacute;n normal.")
                + bullets([("M&aacute;s claro (+):","para un look suave y luminoso."),
                           ("M&aacute;s oscuro (-):","para guardar un cielo brillante o hacer sombras profundas.")])
                + note("T&uacute; decides en el momento si subes o bajas a prop&oacute;sito."))
            h+=card("LA CAMINATA / 24 FOTOS","Sal a Capturar",
                bullets([("8 fotos de cada concepto:","24 en total."),
                         ("Planea cada foto:","no hay segunda mirada."),
                         ("Recuerda el lugar:","lo vas a necesitar para Adivina el Lugar.")]))
            h+=card("DESCARGA / SIN MIRAR","Descarga Tus Fotos Sin Mirarlas",
                steps([("Copia solo tus 24 fotos:","conecta la tarjeta y copia tus archivos."),
                       ("RAW a su carpeta:","pon tus archivos RAW en <strong>RAW Images</strong>."),
                       ("JPEG a su carpeta:","pon tus archivos JPEG en <strong>JPG Images</strong>."),
                       ("No las abras:","las ves por primera vez el d&iacute;a de la revelaci&oacute;n.")]))
            h+=card("HOJA 12-UP / DESPU&Eacute;S DE LA REVELACI&Oacute;N","Arma Tu Hoja de Contacto 12-Up",
                steps([("Selecciona tus 24 fotos:","en Lightroom Classic, despu&eacute;s de la revelaci&oacute;n."),
                       ("Elige el ajuste 12-Up:","en el m&oacute;dulo Print, en tus User Templates."),
                       ("Imprime a archivo:","haz clic en <strong>Print to File</strong>. Sale un JPG de alta resoluci&oacute;n."),
                       ("S&uacute;belo aqu&iacute;:","a esta tarea de Canvas.")])
                + cs_note_12up(True))
            h+=next_up("SIGUIENTE &middot; PASO 04 - La Revelaci&oacute;n","Mira tus 24 fotos por primera vez y juega Adivina el Lugar con la clase.")
        else:
            h=banner(f"Module {MOD} &bull; Step 03","Capture &amp; Offload","Capture your 24 frames with only the viewfinder, then offload them without looking.","#espanol","Clic para Espa&ntilde;ol", HICON_PHOTO_WALK)
            h+=type_card("photo-walk","Step 03 &middot; Capture","Your Camera Is Now a Film Camera",
                para("Your camera screen is closed and taped. From now on, all you have is the <strong>viewfinder</strong> and your <strong>light meter</strong>.")
                + para("You work with a partner and <strong>one camera</strong>. One partner captures today. You switch tomorrow. The partner who is not capturing helps: read the Capture List, count the frames, and note where each photo was taken."))
            h+=deliverables_box(False,[("12-Up contact sheets:","of all 24 frames, as a high-resolution JPG (2 pages). You make them after the reveal. Due Friday.")],files=2)
            h+=camera_card(False)
            h+=card("READ THE METER / OVER OR UNDER ON PURPOSE","The Light Meter",
                para("The meter is the scale at the bottom of your viewfinder. The mark in the middle (<strong>0</strong>) is a normal exposure.")
                + bullets([("Go brighter (+):","for a light, airy look."),
                           ("Go darker (-):","to keep a bright sky or make deep shadows.")])
                + note("You choose, in the moment, to go over or under on purpose."))
            h+=card("THE WALK / 24 FRAMES","Go Capture",
                bullets([("8 frames for each concept:","24 total."),
                         ("Plan each frame:","there is no second look."),
                         ("Remember the spot:","you need it for Guess the Spot.")]))
            h+=card("OFFLOAD / NO PEEKING","Offload Without Looking",
                steps([("Copy only your 24 frames:","connect the card and copy your files."),
                       ("RAW to its folder:","put your RAW files in <strong>RAW Images</strong>."),
                       ("JPEG to its folder:","put your JPEG files in <strong>JPG Images</strong>."),
                       ("Do not open them:","you see them for the first time on reveal day.")]))
            h+=card("12-UP / AFTER THE REVEAL","Build Your 12-Up Contact Sheet",
                steps([("Select your 24 frames:","in Lightroom Classic, after the reveal."),
                       ("Choose the 12-Up preset:","in the Print module, under your User Templates."),
                       ("Print to file:","click <strong>Print to File</strong>. You get a high-resolution JPG."),
                       ("Upload it here:","to this Canvas assignment.")])
                + cs_note_12up(False))
            h+=next_up("UP NEXT &middot; STEP 04 - The Reveal","See your 24 frames for the first time and play Guess the Spot with the class.")
        return h
    n,b=page_nav(2)
    return wrap_page(f"Step 3: Capture and Offload | Blind Roll | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 04: The Reveal =================
def step04():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 04","La Revelaci&oacute;n","Mira tus 24 fotos por primera vez y juega Adivina el Lugar.","#top","Back to English", HICON_DESIGN)
            h+=type_card("edit","Paso 04 &middot; La Revelaci&oacute;n","Este Es el Momento",
                para("Importa tus 24 fotos a <strong>Lightroom Classic</strong> y m&iacute;ralas por primera vez. Luego juega <strong>Adivina el Lugar</strong>: muestra una foto y deja que la clase adivine d&oacute;nde estabas parado."))
            h+=deliverables_box(True,[("Tus 3 mejores fotos:","en JPEG, <strong>sin editar</strong> (tal como salieron de la c&aacute;mara).")],files=3)
            h+=card("LA REVELACI&Oacute;N / PASO A PASO","Mira, Arma y Selecciona",
                steps([("Importa:","abre Lightroom Classic e importa tus archivos RAW y JPEG."),
                       ("Mira las 24:","por primera vez. Sin borrar."),
                       ("Haz tu hoja 12-Up:","sigue los pasos del Paso 03 y entr&eacute;gala all&aacute;."),
                       ("Selecciona tus 3 mejores:","exporta las versiones JPEG sin editar."),
                       ("Juega Adivina el Lugar:","con la clase.")]))
            h+=next_up("SIGUIENTE &middot; PASO 05 - Tus 6 Finales","Selecciona tus 6 mejores fotos y ed&iacute;talas con el preset de pel&iacute;cula.")
        else:
            h=banner(f"Module {MOD} &bull; Step 04","The Reveal","See your 24 frames for the first time and play Guess the Spot.","#espanol","Clic para Espa&ntilde;ol", HICON_DESIGN)
            h+=type_card("edit","Step 04 &middot; The Reveal","This Is the Moment",
                para("Import your 24 frames into <strong>Lightroom Classic</strong> and see them for the first time. Then play <strong>Guess the Spot</strong>: show a photo and let the class guess where you were standing."))
            h+=deliverables_box(False,[("Your best 3 frames:","as JPEGs, <strong>unedited</strong> (straight from the camera).")],files=3)
            h+=card("THE REVEAL / STEP BY STEP","Look, Build, and Select",
                steps([("Import:","open Lightroom Classic and import your RAW and JPEG files."),
                       ("Look at all 24:","for the first time. No deleting."),
                       ("Make your 12-Up:","follow the steps on Step 03 and turn it in there."),
                       ("Select your best 3:","export the JPEG versions with no edits."),
                       ("Play Guess the Spot:","with the class.")]))
            h+=next_up("UP NEXT &middot; STEP 05 - Final 6","Select your 6 strongest frames and edit them with the film preset.")
        return h
    n,b=page_nav(3)
    return wrap_page(f"Step 4: The Reveal | Blind Roll | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 05: Final 6 =================
def step05():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 05","Tus 6 Finales","Selecciona tus 6 mejores fotos y ed&iacute;talas con el preset de pel&iacute;cula.","#top","Back to English", HICON_DESIGN)
            h+=type_card("edit","Paso 05 &middot; Edita","Dale un Look de Pel&iacute;cula",
                para("Ahora editas. Selecciona tus <strong>6 mejores</strong> fotos y ed&iacute;talas desde RAW con el <strong>preset de pel&iacute;cula Blind Roll</strong>. Est&aacute; en tu carpeta del proyecto."))
            h+=deliverables_box(True,[("6 fotos editadas:","JPG, desde RAW, con el preset de pel&iacute;cula."),
                                      ("1 hoja de contacto 6-Up:","JPG de alta resoluci&oacute;n, con tus 6 finales.")],files=7)
            h+=card("EDITA / SIMPLE","Cuatro Pasos",
                steps([("Instala el preset:","en el m&oacute;dulo Develop, haz clic en <strong>+</strong> junto a Presets y elige <strong>Import Presets</strong>. Elige el archivo .xmp de tu carpeta."),
                       ("Apl&iacute;calo:","haz clic en <strong>Blind Roll Film</strong> en cada una de tus 6 fotos."),
                       ("Ajusta un poco:","exposici&oacute;n y recorte, nada m&aacute;s."),
                       ("Exporta:","tus 6 fotos como JPG. Luego haz tu hoja 6-Up con <strong>Print to File</strong>.")])
                + cs_note_6up(True))
            h+=next_up("SIGUIENTE &middot; PASO 06 - Reflexi&oacute;n","Cuenta c&oacute;mo te fue trabajar sin pantalla.")
        else:
            h=banner(f"Module {MOD} &bull; Step 05","Final 6","Select your 6 strongest frames and edit them with the film preset.","#espanol","Clic para Espa&ntilde;ol", HICON_DESIGN)
            h+=type_card("edit","Step 05 &middot; Edit","Give It a Film Look",
                para("Now you edit. Select your <strong>6 strongest</strong> frames and edit them from RAW with the <strong>Blind Roll Film preset</strong>. It is in your project folder."))
            h+=deliverables_box(False,[("6 edited photos:","JPG, from RAW, with the film preset."),
                                       ("1 contact sheet (6-Up):","high-resolution JPG, showing your final 6.")],files=7)
            h+=card("EDIT / KEEP IT SIMPLE","Four Moves",
                steps([("Install the preset:","in the Develop module, click <strong>+</strong> next to Presets and choose <strong>Import Presets</strong>. Pick the .xmp file in your folder."),
                       ("Apply it:","click <strong>Blind Roll Film</strong> on each of your 6 photos."),
                       ("Adjust a little:","exposure and crop, nothing more."),
                       ("Export:","your 6 photos as JPGs. Then make your 6-Up with <strong>Print to File</strong>.")])
                + cs_note_6up(False))
            h+=next_up("UP NEXT &middot; STEP 06 - Reflection","Tell how it went working with no screen.")
        return h
    n,b=page_nav(4)
    return wrap_page(f"Step 5: Final 6 | Blind Roll | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 06: Reflection =================
def step06():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 06","Reflexi&oacute;n","Cuenta c&oacute;mo te fue trabajar sin pantalla.","#top","Back to English", HICON_REFLECT)
            h+=type_card("reflection","Paso 06 &middot; Reflexiona","Completa la Reflexi&oacute;n",
                para("Abre el documento de reflexi&oacute;n en <strong>Pages</strong>. Est&aacute; en tu carpeta del proyecto. Escribe en oraciones completas y s&eacute; honesto.")
                + bullets([("Sin pantalla:","&iquest;c&oacute;mo se sinti&oacute; trabajar solo con el visor?"),
                           ("El medidor:","&iquest;cu&aacute;ndo subiste o bajaste la exposici&oacute;n a prop&oacute;sito?"),
                           ("La revelaci&oacute;n:","&iquest;qu&eacute; te sorprendi&oacute; al ver tus fotos?")]))
            h+=deliverables_box(True,[("1 reflexi&oacute;n:","tu documento de Pages (.pages) completado.")])
            h+=next_up("M&Oacute;DULO COMPLETO","Buen trabajo. Trabajaste como un fot&oacute;grafo de pel&iacute;cula: planeaste cada foto, confiaste en tu medidor y esperaste la revelaci&oacute;n.")
        else:
            h=banner(f"Module {MOD} &bull; Step 06","Reflection","Tell how it went working with no screen.","#espanol","Clic para Espa&ntilde;ol", HICON_REFLECT)
            h+=type_card("reflection","Step 06 &middot; Reflect","Complete the Reflection",
                para("Open the reflection document in <strong>Pages</strong>. It is in your project folder. Write in full sentences and be honest.")
                + bullets([("No screen:","how did it feel to work with only the viewfinder?"),
                           ("The meter:","when did you go brighter or darker on purpose?"),
                           ("The reveal:","what surprised you when you saw your photos?")]))
            h+=deliverables_box(False,[("1 reflection:","your completed Pages document (.pages).")])
            h+=next_up("MODULE COMPLETE","Great work. You worked like a film photographer: you planned every frame, trusted your meter, and waited for the reveal.")
        return h
    n,b=page_nav(5)
    return wrap_page(f"Step 6: Reflection | Blind Roll | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

for fname,gen in zip(PAGES,[overview,step02,step03,step04,step05,step06]):
    html=ent(gen())
    ban_check(html, fname)
    assert "—" not in html and "&mdash;" not in html, "em dash in "+fname
    assert "–" not in html and "&ndash;" not in html, "en dash in "+fname
    open(os.path.join(ROOT,"curriculum/shared",fname),"w",encoding="utf-8").write(html)
    print("wrote", fname, len(html), "bytes")
