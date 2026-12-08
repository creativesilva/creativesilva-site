#!/usr/bin/env python3
# Build the PANORAMA module (Photography 1A only), Module 14. Mr. Silva, 2026-12-08.
# Repurposed from last year's Photo 1A "12.A Project: Photomerge Panorama" into the current
# framework. Partner photo walk with a Canon EOS R50 on a tripod: one Camera Operator, one Grip.
# Day 1 / Day 2 the partners switch roles. Each student captures 3 panoramas (5 horizontal frames,
# panned left to right, overlapping) in RAW, then stitches them in Lightroom Classic
# (Photo > Photo Merge > Panorama). Big landscapes OR a close-up (50mm on a bush or flowers).
# Pages: Step 01 Overview (ungraded, project folder) + Step 02 Capture & Contact (12-Up of every
# frame) + Step 03 Cull & Edit (best 2 panoramas, 2 different places, no contact sheet) +
# Step 04 Reflection (.docx). Dark teal angular framework, bilingual EN/ES, 5th grade.
# Camera-kit module: no own-device honesty note. No due-date calendar.
import os
from silva_framework import *

ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
AREA="Photography Folder"
MOD="14"; LABEL="Photography 1A"; PREFIX="photo1"
ZIP_EN=f"{SITE}/assets/templates/panorama/Panorama-Project-Folder-EN.zip"
ZIP_ES=f"{SITE}/assets/templates/panorama/Panorama-Project-Folder-ES.zip"

# Hero stays OFF until the V.E.R.A. image is placed. A missing image renders nothing.
IMG=f"{SITE}/assets/images/panorama"
HERO=f"{IMG}/panorama-hero-v1.jpg"
HAVE_HERO=True
S2_FLOAT=f"{IMG}/panorama-step02-float-v1.jpg"

OVER=f"{PREFIX}-panorama-overview.html"
S2=f"{PREFIX}-panorama-step02-capture-contact.html"
S3=f"{PREFIX}-panorama-step03-cull-edit.html"
S4=f"{PREFIX}-panorama-step04-reflection.html"
PAGES=[OVER,S2,S3,S4]

STANDARDS=[
  {"code":"MA:Cr1.1","en_tier":"Media Arts","es_tier":"Artes Medi&aacute;ticas",
   "en_title":"Generate &amp; Conceptualize","es_title":"Genera y Conceptualiza",
   "en_desc":"You pick a place and plan a wide view, or a close-up, before you set up the tripod.",
   "es_desc":"Eliges un lugar y planeas una vista amplia, o un acercamiento, antes de armar el tr&iacute;pode."},
  {"code":"MA:Pr5.1","en_tier":"Media Arts","es_tier":"Artes Medi&aacute;ticas",
   "en_title":"Develop &amp; Refine Techniques","es_title":"Desarrolla y Refina T&eacute;cnicas",
   "en_desc":"You pan a camera on a tripod and stitch five frames into one panorama in Lightroom.",
   "es_desc":"Paneas una c&aacute;mara en un tr&iacute;pode y unes cinco fotos en una panor&aacute;mica en Lightroom."},
  {"code":"MA:Re7.1","en_tier":"Media Arts","es_tier":"Artes Medi&aacute;ticas",
   "en_title":"Perceive &amp; Analyze","es_title":"Percibe y Analiza",
   "en_desc":"You judge which two panoramas are your strongest and explain why.",
   "es_desc":"Decides cu&aacute;les dos panor&aacute;micas son las m&aacute;s fuertes y explicas por qu&eacute;."},
  {"code":"AME.A9.0","en_tier":"CTE","es_tier":"CTE",
   "en_title":"Leadership &amp; Teamwork","es_title":"Liderazgo y Trabajo en Equipo",
   "en_desc":"You work as a Camera Operator and a Grip, and you switch roles with your partner.",
   "es_desc":"Trabajas como Operador de C&aacute;mara y como Grip, y cambias de rol con tu compa&ntilde;ero."},
]

# Vocab audit (2026-12-08): Panorama, Tripod, Grip, Overlap, and Stitch are new. Depth of Field is
# reused from Aperture Portrait / Tiny Things with the SAME definition.
VOCAB_EN=[
  ("Panorama","One extra-wide photo made by joining several photos taken side by side."),
  ("Tripod","A stand with three legs that holds your camera steady and level."),
  ("Grip","The crew member who sets up and handles the camera gear, like the tripod."),
  ("Overlap","The part of a frame that repeats in the next frame. Lightroom uses it to match your photos."),
  ("Stitch","To join several photos into one. Lightroom stitches your five frames into a panorama."),
  ("Depth of Field","How much of the photo is in focus, from near to far. Wide aperture = shallow (blurry background); small aperture = deep (more in focus)."),
]
VOCAB_ES=[
  ("Panorama (Panor&aacute;mica)","Una foto extra ancha hecha al unir varias fotos tomadas una al lado de la otra."),
  ("Tripod (Tr&iacute;pode)","Un soporte con tres patas que mantiene tu c&aacute;mara firme y nivelada."),
  ("Grip","El miembro del equipo que arma y maneja el equipo de la c&aacute;mara, como el tr&iacute;pode."),
  ("Overlap (Traslape)","La parte de una foto que se repite en la siguiente foto. Lightroom la usa para unir tus fotos."),
  ("Stitch (Unir)","Juntar varias fotos en una. Lightroom une tus cinco fotos en una panor&aacute;mica."),
  ("Depth of Field (Profundidad de Campo)","Cu&aacute;nto de la foto est&aacute; enfocado, de cerca a lejos. Apertura amplia = poca (fondo borroso); apertura peque&ntilde;a = mucha (m&aacute;s enfocado)."),
]

def overlap_diagram(es):
    # Five see-through frames that overlap by about one third. Frames alternate teal and orange and
    # step up and down, so each shared strip (where two colors mix) is easy to see: that shared part
    # is what Lightroom matches. Flex + negative margins only (Canvas-safe, no absolute positioning).
    def frame(n):
        teal = n % 2 == 1
        col, fill = ("#00b8b8", "rgba(0,184,184,0.30)") if teal else ("#FF6B1A", "rgba(255,107,26,0.30)")
        return (f'<div style="flex:0 0 24%;height:62px;margin-left:{"0" if n==1 else "-8%"};margin-top:{"0" if teal else "18px"};'
                f'background:{fill};border:2px solid {col};box-sizing:border-box;display:flex;'
                f'align-items:{"flex-start" if teal else "flex-end"};justify-content:center;padding:3px 0;">'
                f'<span style="font-size:11pt;color:#ffffff;"><strong>{n}</strong></span></div>')
    frames=''.join(frame(n) for n in range(1,6))
    cap=("Las franjas donde se mezclan los colores son el traslape. Cada foto repite como un tercio de la anterior." if es
         else "The strips where the colors mix are the overlap. Each frame repeats about one third of the one before it.")
    return ('<div style="background:#050707;border:1px solid rgba(0,184,184,0.30);padding:14px 8px 16px;margin:8px 0 6px;">'
      f'<div style="display:flex;justify-content:center;align-items:flex-start;">{frames}</div></div>'
      f'<div style="font-size:10.5pt;color:#80e0e0;text-align:center;letter-spacing:0.08em;text-transform:uppercase;margin-bottom:14px;line-height:1.5;"><strong>{cap}</strong></div>')

def camera_card(es):
    # Red camera-settings section (a RECOMMENDED start for a sunny day). RAW lives ONLY here.
    # Canon EOS R50 terms: Main Dial (shutter), lens control ring (aperture, set by Mr. Silva),
    # ISO button + Main Dial, shutter button halfway, exposure level indicator.
    red="#f90101"
    if es:
        title="Ajustes de C&aacute;mara"
        rows=[("Modo","M (Manual)"),("Calidad de imagen","RAW"),("Apertura","f/12"),
              ("Velocidad de obturaci&oacute;n","1/200"),("ISO","100"),("Balance de blancos","Luz de d&iacute;a (Daylight)"),
              ("Orientaci&oacute;n","Horizontal")]
        lead=("Estos son los ajustes recomendados para un d&iacute;a soleado. <strong>f/12</strong> te da mucha "
              "profundidad de campo, as&iacute; todo queda enfocado, de cerca a lejos. Usa los <strong>mismos ajustes</strong> en las 5 fotos.")
        ctrl=[("Velocidad de obturaci&oacute;n:","gira el <strong>dial principal</strong> (el dial de arriba, junto al bot&oacute;n del obturador)."),
              ("Apertura:","gira el <strong>anillo de control</strong> en el frente de tu lente."),
              ("ISO:","presiona el <strong>bot&oacute;n ISO</strong> arriba de la c&aacute;mara, luego gira el dial principal."),
              ("Revisa el medidor:","presiona el bot&oacute;n del obturador hasta la mitad. La marca debe estar cerca del <strong>0</strong>.")]
        tail="Si la foto sale muy oscura o muy clara, cambia solo la velocidad de obturaci&oacute;n. Luego no la cambies hasta terminar las 5 fotos."
    else:
        title="Camera Settings"
        rows=[("Mode","M (Manual)"),("Image Quality","RAW"),("Aperture","f/12"),
              ("Shutter Speed","1/200"),("ISO","100"),("White Balance","Daylight"),("Orientation","Horizontal")]
        lead=("These are the recommended settings for a sunny day. <strong>f/12</strong> gives you a large "
              "depth of field, so everything is in focus, from near to far. Use the <strong>same settings</strong> for all 5 frames.")
        ctrl=[("Shutter speed:","turn the <strong>Main Dial</strong> (the dial on top, next to the shutter button)."),
              ("Aperture:","turn the <strong>control ring</strong> on the front of your lens."),
              ("ISO:","press the <strong>ISO button</strong> on top of the camera, then turn the Main Dial."),
              ("Check the meter:","press the shutter button halfway. The mark should sit near <strong>0</strong>.")]
        tail="If the photo is too dark or too bright, change only the shutter speed. Then leave it alone until all 5 frames are done."
    td='border:1px solid rgba(249,1,1,0.35);padding:9px 12px;font-size:12.5pt;color:rgba(255,255,255,0.92);background:rgba(0,0,0,0.45);'
    table=('<table style="width:100%;border-collapse:collapse;table-layout:fixed;margin-bottom:16px;"><tbody>'
      + ''.join(f'<tr><td style="{td}width:42%;color:#ff8f8f;"><strong>{a}</strong></td><td style="{td}"><strong>{b}</strong></td></tr>' for a,b in rows)
      + '</tbody></table>')
    return (f'<div style="background:linear-gradient(180deg,rgba(249,1,1,0.06) 0%,rgba(249,1,1,0.02) 100%);border:1px solid rgba(249,1,1,0.26);border-left:6px solid {red};padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      + section_header(CAMSET_ICON, title, "#f90101", "#ff8f8f")
      + f'<div style="margin-bottom:14px;line-height:1.7;"><span style="font-size:14pt;color:rgba(255,255,255,0.88);">{lead}</span></div>'
      + table + steps(ctrl, accent=red)
      + f'<div style="background:rgba(249,1,1,0.10);border:1px solid rgba(249,1,1,0.30);border-left:4px solid {red};padding:11px 14px;font-size:12pt;color:rgba(255,255,255,0.92);line-height:1.55;">{tail}</div></div>')

def downloads_block(es):
    if es:
        heading="Descarga Tus Archivos"
        lead=("Descarga la carpeta del proyecto Panorama. Adentro tienes una carpeta <strong>RAW Images</strong> "
              "y tu documento de <strong>reflexi&oacute;n</strong> de Word.")
        btn=dl_link(ZIP_ES,"Carpeta del Proyecto Panorama (ZIP)",row=True)
    else:
        heading="Download Your Files"
        lead=("Download the Panorama project folder. Inside you have a <strong>RAW Images</strong> folder "
              "and your Word <strong>reflection</strong> document.")
        btn=dl_link(ZIP_EN,"Panorama Project Folder (ZIP)",row=True)
    return ('<div style="background:linear-gradient(180deg,rgba(255,107,26,0.12) 0%,rgba(255,107,26,0.03) 100%);border:1px solid rgba(255,107,26,0.30);border-left:6px solid #FF6B1A;padding:30px;overflow:hidden;position:relative;margin-bottom:24px;">'
      + section_header(DL_ICON, heading, "#FF6B1A", "#ffb27c") + para(lead)
      + f'<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:8px;">{btn}</div>'
      + folder_note(es, AREA) + '</div>')

def nav(current,dots,stepnav):
    return ('      <div class="silva-breadcrumb">\n'
            '        <a href="/curriculum.html">Curriculum Catalog</a>\n'
            '        <span class="bc-sep">&rsaquo;</span>\n'
            f'        <a href="{OVER}" class="bc-hide-sm">Panorama</a>\n'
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

# ================= STEP 01: Overview (ungraded) =================
def overview():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 01","Panor&aacute;mica","Cinco fotos. Un tr&iacute;pode. Una foto extra ancha. Lee esta p&aacute;gina y ve al Paso 02.","#top","Back to English", HICON_PHOTO_WALK)
            h+=type_card("overview","Paso 01 &middot; Resumen","Haz una Foto Extra Ancha",
                para("Una <strong>panor&aacute;mica</strong> es una foto extra ancha. La haces con <strong>5 fotos</strong> tomadas de izquierda a derecha. Luego Lightroom las une en una sola foto.")
                + para("Trabajas en pareja con una Canon EOS R50 en un <strong>tr&iacute;pode</strong>. Uno es el <strong>Operador de C&aacute;mara</strong> y el otro es el <strong>Grip</strong>.")
                + (framed(HERO,"Dos estudiantes de pie detrDos estudiantes de fotograf&iacute;a hacen una panor&aacute;mica con una c&aacute;mara en un tr&iacute;pode en el campusaacute;s de una cDos estudiantes de fotograf&iacute;a hacen una panor&aacute;mica con una c&aacute;mara en un tr&iacute;pode en el campusaacute;mara en un trDos estudiantes de fotograf&iacute;a hacen una panor&aacute;mica con una c&aacute;mara en un tr&iacute;pode en el campusiacute;pode que apunta a la Academia de Artes de PV") if HAVE_HERO else ""))
            h+=card("EL PLAN / DOS D&Iacute;AS","Tu Plan",
                bullets([("D&iacute;a 1:","un compa&ntilde;ero es el Operador de C&aacute;mara. El otro es el Grip."),
                         ("D&iacute;a 2:","cambian de rol. El Grip ahora es el Operador de C&aacute;mara."),
                         ("Cada uno captura 3 panor&aacute;micas:","5 fotos cada una."),
                         ("Entregas tus 2 mejores:","de 2 lugares diferentes.")]))
            h+=card("IDEAS / GRANDE O DE CERCA","No Tiene Que Ser un Paisaje",
                para("Una panor&aacute;mica puede ser una vista grande, como el campus o el cielo. Tambi&eacute;n puede ser algo de cerca.")
                + bullets([("Vista grande:","un edificio, un campo o una fila de &aacute;rboles."),
                           ("De cerca:","usa un lente de <strong>50mm</strong> para capturar un arbusto, unas flores o unas hojas.")]))
            h+=downloads_block(True)
            h+=card("C&Oacute;MO FUNCIONA / TUS PASOS","De 5 Fotos a 1 Panor&aacute;mica",
                para("Ahora est&aacute;s en el Paso 01. Esto es lo que sigue.")
                + bullets([("Paso 02 &middot; Captura y Contacto:","captura 3 panor&aacute;micas y arma tu hoja de contacto 12-Up."),
                           ("Paso 03 &middot; Selecci&oacute;n y Edici&oacute;n:","une y edita tus 2 mejores panor&aacute;micas."),
                           ("Paso 04 &middot; Reflexi&oacute;n:","cuenta c&oacute;mo te fue.")]))
            h+=standards_box(True, STANDARDS)
            h+=resources_card("Palabras Clave", vocab_grid("Conoce Estas Palabras",
                "Estas palabras clave son importantes para este proyecto. Toca cada una para ver qu&eacute; significa.", VOCAB_ES, es=True), True)
            h+=next_up("SIGUIENTE &middot; PASO 02 - Captura y Contacto","Arma el tr&iacute;pode, aprende el traslape y captura tus 3 panor&aacute;micas.")
        else:
            h=banner(f"Module {MOD} &bull; Step 01","Panorama","Five frames. One tripod. One extra-wide photo. Read this page, then go to Step 02.","#espanol","Clic para Espa&ntilde;ol", HICON_PHOTO_WALK)
            h+=type_card("overview","Step 01 &middot; Overview","Make One Extra-Wide Photo",
                para("A <strong>panorama</strong> is an extra-wide photo. You make it with <strong>5 frames</strong> taken from left to right. Then Lightroom joins them into one photo.")
                + para("You work with a partner and a Canon EOS R50 on a <strong>tripod</strong>. One of you is the <strong>Camera Operator</strong>. The other is the <strong>Grip</strong>.")
                + (framed(HERO,"Two students stand behind a camera on a tripod aimed at the PV Academy of Arts") if HAVE_HERO else ""))
            h+=card("THE PLAN / TWO DAYS","Your Plan",
                bullets([("Day 1:","one partner is the Camera Operator. The other is the Grip."),
                         ("Day 2:","you switch roles. The Grip is now the Camera Operator."),
                         ("Each of you captures 3 panoramas:","5 frames each."),
                         ("Turn in your best 2:","from 2 different places.")]))
            h+=card("IDEAS / BIG OR CLOSE","It Does Not Have to Be a Landscape",
                para("A panorama can be a big view, like the campus or the sky. It can also be something up close.")
                + bullets([("Big view:","a building, a field, or a row of trees."),
                           ("Up close:","use a <strong>50mm</strong> lens to capture a bush, some flowers, or leaves.")]))
            h+=downloads_block(False)
            h+=card("HOW THIS WORKS / YOUR STEPS","From 5 Frames to 1 Panorama",
                para("You are on Step 01 now. Here is what comes next.")
                + bullets([("Step 02 &middot; Capture &amp; Contact:","capture 3 panoramas and build your 12-Up contact sheet."),
                           ("Step 03 &middot; Cull &amp; Edit:","stitch and edit your best 2 panoramas."),
                           ("Step 04 &middot; Reflection:","tell how it went.")]))
            h+=standards_box(False, STANDARDS)
            h+=resources_card("Key Words", vocab_grid("Know These Words",
                "These key words are important for this project. Tap each one to see what it means.", VOCAB_EN, es=False), False)
            h+=next_up("UP NEXT &middot; STEP 02 - Capture &amp; Contact","Set up the tripod, learn overlap, and capture your 3 panoramas.")
        return h
    n,b=page_nav(0)
    return wrap_page(f"Panorama: Start Here | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 02: Capture & Contact =================
def step02():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 02","Captura y Contacto","Captura 3 panor&aacute;micas, luego arma tu hoja de contacto 12-Up.","#top","Back to English", HICON_PHOTO_WALK)
            h+=type_card("photo-walk","Paso 02 &middot; Captura","Dos Roles, Un Tr&iacute;pode",
                para("Trabajas en pareja. Hoy uno de ustedes es el <strong>Operador de C&aacute;mara</strong> y el otro es el <strong>Grip</strong>. Ma&ntilde;ana cambian.")
                + bullets([("Operador de C&aacute;mara:","pone los ajustes, encuadra cada foto y presiona el obturador."),
                           ("Grip:","arma y nivela el tr&iacute;pode, cuida el equipo y cuenta las 5 fotos.")]))
            h+=deliverables_box(True,[("Hoja de contacto 12-Up:","todas las fotos que capturaste, sin editar, en JPG de alta resoluci&oacute;n (15 fotos llenan 2 p&aacute;ginas).")],files=2)
            h+=camera_card(True)
            h+=card("EL TRASLAPE / LA PARTE M&Aacute;S IMPORTANTE","Traslapa Cada Foto",
                para("Lightroom une tus fotos como piezas de un rompecabezas. Para encajar, cada foto necesita <strong>repetir una parte</strong> de la foto anterior.")
                + overlap_diagram(True)
                + steps([("Busca una marca:","mira algo en el lado derecho de tu foto, como un &aacute;rbol o un poste."),
                         ("Toma la foto.",""),
                         ("Panea a la derecha:","gira la c&aacute;mara hasta que esa marca est&eacute; del lado izquierdo de tu pantalla."),
                         ("Toma la siguiente foto.","Repite hasta tener 5 fotos.")])
                + note("Si no traslapas lo suficiente, Lightroom no puede unir tus fotos."))
            h+=card("LA CAMINATA / 3 PANOR&Aacute;MICAS","Captura Tus Panor&aacute;micas",
                float_right(S2_FLOAT,"Varias fotos separadas de unas monta&ntilde;as unidas en una sola panor&aacute;mica","Fotos separadas se unen en una panor&aacute;mica. Necesitas 5. Una 6.&ordf; es opcional.")
                + steps([("Arma el tr&iacute;pode:","el Grip lo pone firme y nivelado."),
                       ("Pon la c&aacute;mara horizontal:","con los ajustes recomendados."),
                       ("Empieza a la izquierda:","toma 5 fotos de izquierda a derecha, con traslape. Una 6.&ordf; foto es opcional."),
                       ("Cambia de lugar:","captura 3 panor&aacute;micas en total, en lugares diferentes.")]))
            h+=card("DESCARGA Y CONTACTO / 12-UP","Arma Tu Hoja de Contacto 12-Up",
                steps([("Copia tus fotos:","conecta la tarjeta y copia tus archivos RAW a la carpeta <strong>RAW Images</strong> de tu carpeta del proyecto."),
                       ("Importa todo:","a Lightroom Classic."),
                       ("Elige el ajuste 12-Up:","en el m&oacute;dulo Print, en tus User Templates."),
                       ("Imprime a archivo:","haz clic en <strong>Print to File</strong>. Sale un JPG de alta resoluci&oacute;n."),
                       ("S&uacute;bela:","a esta tarea de Canvas.")])
                + cs_note_12up(True))
            h+=next_up("SIGUIENTE &middot; PASO 03 - Selecci&oacute;n y Edici&oacute;n","Une tus fotos en Lightroom y edita tus 2 mejores panor&aacute;micas.")
        else:
            h=banner(f"Module {MOD} &bull; Step 02","Capture &amp; Contact","Capture 3 panoramas, then build your 12-Up contact sheet.","#espanol","Clic para Espa&ntilde;ol", HICON_PHOTO_WALK)
            h+=type_card("photo-walk","Step 02 &middot; Capture","Two Roles, One Tripod",
                para("You work with a partner. Today one of you is the <strong>Camera Operator</strong> and the other is the <strong>Grip</strong>. Tomorrow you switch.")
                + bullets([("Camera Operator:","sets the settings, frames each photo, and presses the shutter."),
                           ("Grip:","sets up and levels the tripod, keeps the gear safe, and counts the 5 frames.")]))
            h+=deliverables_box(False,[("12-Up contact sheet:","every frame you captured, unedited, as high-resolution JPGs (15 frames fill 2 pages).")],files=2)
            h+=camera_card(False)
            h+=card("OVERLAP / THE MOST IMPORTANT PART","Overlap Every Frame",
                para("Lightroom joins your frames like puzzle pieces. To fit together, each frame has to <strong>repeat part</strong> of the frame before it.")
                + overlap_diagram(False)
                + steps([("Find a marker:","look at something on the right side of your frame, like a tree or a pole."),
                         ("Take the frame.",""),
                         ("Pan right:","turn the camera until that marker is on the left side of your screen."),
                         ("Take the next frame.","Repeat until you have 5 frames.")])
                + note("If you do not overlap enough, Lightroom cannot stitch your frames."))
            h+=card("THE WALK / 3 PANORAMAS","Capture Your Panoramas",
                float_right(S2_FLOAT,"Several separate frames of mountains merged into one panorama","Separate frames merge into one panorama. You need 5. A 6th is optional.")
                + steps([("Set up the tripod:","the Grip makes it steady and level."),
                       ("Turn the camera horizontal:","with the recommended settings."),
                       ("Start on the left:","take 5 frames from left to right, with overlap. A 6th frame is optional."),
                       ("Move to a new place:","capture 3 panoramas in all, in different places.")]))
            h+=card("OFFLOAD &amp; CONTACT / 12-UP","Build Your 12-Up Contact Sheet",
                steps([("Copy your frames:","connect the card and copy your RAW files into the <strong>RAW Images</strong> folder in your project folder."),
                       ("Import them all:","into Lightroom Classic."),
                       ("Choose the 12-Up preset:","in the Print module, under your User Templates."),
                       ("Print to file:","click <strong>Print to File</strong>. You get a high-resolution JPG."),
                       ("Upload it:","to this Canvas assignment.")])
                + cs_note_12up(False))
            h+=next_up("UP NEXT &middot; STEP 03 - Cull &amp; Edit","Stitch your frames in Lightroom and edit your best 2 panoramas.")
        return h
    n,b=page_nav(1)
    return wrap_page(f"Step 2: Capture and Contact | Panorama | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 03: Cull & Edit =================
def step03():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 03","Selecci&oacute;n y Edici&oacute;n","Une tus fotos en Lightroom y edita tus 2 mejores panor&aacute;micas.","#top","Back to English", HICON_DESIGN)
            h+=type_card("edit","Paso 03 &middot; Edita","Une y Pule Tus Panor&aacute;micas",
                para("Selecciona tus <strong>2 mejores</strong> panor&aacute;micas, de <strong>2 lugares diferentes</strong>. Lightroom une las 5 fotos de cada una. Luego las editas hasta que se vean limpias y pulidas."))
            h+=deliverables_box(True,[("2 panor&aacute;micas editadas:","de 2 lugares diferentes, cada una exportada como JPG de alta resoluci&oacute;n.")],files=2)
            h+=card("UNE / EN LIGHTROOM","Une Tus 5 Fotos",
                steps([("Selecciona las 5 fotos:","en el m&oacute;dulo Library, haz clic en la primera foto. Mant&eacute;n <strong>Shift</strong> y haz clic en la quinta."),
                       ("Abre Photo Merge:","en el men&uacute; de arriba, elige <strong>Photo &gt; Photo Merge &gt; Panorama</strong>."),
                       ("Elige Cylindrical:","y marca <strong>Auto Crop</strong> para limpiar las orillas."),
                       ("Haz clic en Merge:","Lightroom hace una foto nueva: tu panor&aacute;mica.")])
                + note("&iquest;No se une? Las fotos no se traslapan lo suficiente. Prueba otra de tus panor&aacute;micas."))
            h+=card("EDITA / SIMPLE","Pule y Exporta",
                steps([("Edita un poco:","exposici&oacute;n, color y recorte, en el m&oacute;dulo Develop."),
                       ("Rev&iacute;sala:","busca orillas raras o partes borrosas."),
                       ("Exporta:","tus 2 panor&aacute;micas como JPG de alta resoluci&oacute;n."),
                       ("S&uacute;belas:","a esta tarea de Canvas.")]))
            h+=next_up("SIGUIENTE &middot; PASO 04 - Reflexi&oacute;n","Cuenta c&oacute;mo te fue con tus panor&aacute;micas.")
        else:
            h=banner(f"Module {MOD} &bull; Step 03","Cull &amp; Edit","Stitch your frames in Lightroom and edit your best 2 panoramas.","#espanol","Clic para Espa&ntilde;ol", HICON_DESIGN)
            h+=type_card("edit","Step 03 &middot; Edit","Stitch and Polish Your Panoramas",
                para("Select your <strong>best 2</strong> panoramas, from <strong>2 different places</strong>. Lightroom stitches the 5 frames of each one. Then you edit them until they look clean and polished."))
            h+=deliverables_box(False,[("2 edited panoramas:","from 2 different places, each one exported as a high-resolution JPG.")],files=2)
            h+=card("STITCH / IN LIGHTROOM","Stitch Your 5 Frames",
                steps([("Select the 5 frames:","in the Library module, click the first frame. Hold <strong>Shift</strong> and click the fifth."),
                       ("Open Photo Merge:","in the top menu, choose <strong>Photo &gt; Photo Merge &gt; Panorama</strong>."),
                       ("Choose Cylindrical:","and check <strong>Auto Crop</strong> to clean up the edges."),
                       ("Click Merge:","Lightroom makes a new photo: your panorama.")])
                + note("Will not stitch? The frames do not overlap enough. Try another one of your panoramas."))
            h+=card("EDIT / KEEP IT SIMPLE","Polish and Export",
                steps([("Edit a little:","exposure, color, and crop, in the Develop module."),
                       ("Check it:","look for odd edges or blurry spots."),
                       ("Export:","your 2 panoramas as high-resolution JPGs."),
                       ("Upload them:","to this Canvas assignment.")]))
            h+=next_up("UP NEXT &middot; STEP 04 - Reflection","Tell how it went with your panoramas.")
        return h
    n,b=page_nav(2)
    return wrap_page(f"Step 3: Cull and Edit | Panorama | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

# ================= STEP 04: Reflection =================
def step04():
    def side(es):
        if es:
            h=banner(f"M&oacute;dulo {MOD} &bull; Paso 04","Reflexi&oacute;n","Cuenta c&oacute;mo te fue con tus panor&aacute;micas.","#top","Back to English", HICON_REFLECT)
            h+=type_card("reflection","Paso 04 &middot; Reflexiona","Completa la Reflexi&oacute;n",
                para("Abre el documento de reflexi&oacute;n de <strong>Word</strong>. Est&aacute; en tu carpeta del proyecto. Escribe en oraciones completas y s&eacute; honesto.")
                + bullets([("Tus dos lugares:","&iquest;por qu&eacute; elegiste esos lugares?"),
                           ("El traslape:","&iquest;c&oacute;mo hiciste que tus fotos se traslaparan?"),
                           ("Los roles:","&iquest;c&oacute;mo te fue como Operador de C&aacute;mara y como Grip?")]))
            h+=deliverables_box(True,[("1 reflexi&oacute;n:","tu documento de Word (.docx) completado.")])
            h+=next_up("M&Oacute;DULO COMPLETO","Buen trabajo. Planeaste cada foto, traslapaste con cuidado y uniste 5 fotos en una panor&aacute;mica.")
        else:
            h=banner(f"Module {MOD} &bull; Step 04","Reflection","Tell how it went with your panoramas.","#espanol","Clic para Espa&ntilde;ol", HICON_REFLECT)
            h+=type_card("reflection","Step 04 &middot; Reflect","Complete the Reflection",
                para("Open the <strong>Word</strong> reflection document. It is in your project folder. Write in full sentences and be honest.")
                + bullets([("Your two places:","why did you pick those places?"),
                           ("Overlap:","how did you make your frames overlap?"),
                           ("The roles:","how did it go as Camera Operator and as Grip?")]))
            h+=deliverables_box(False,[("1 reflection:","your completed Word document (.docx).")])
            h+=next_up("MODULE COMPLETE","Great work. You planned each frame, overlapped with care, and stitched 5 frames into one panorama.")
        return h
    n,b=page_nav(3)
    return wrap_page(f"Step 4: Reflection | Panorama | {LABEL} | PVHS", n, top_wrap(side(False),side(True)), b)

for fname,gen in zip(PAGES,[overview,step02,step03,step04]):
    html=ent(gen())
    ban_check(html, fname)
    assert "—" not in html and "&mdash;" not in html, "em dash in "+fname
    assert "–" not in html and "&ndash;" not in html, "en dash in "+fname
    open(os.path.join(ROOT,"curriculum/shared",fname),"w",encoding="utf-8").write(html)
    print("wrote", fname, len(html), "bytes")
