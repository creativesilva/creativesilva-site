// Canonical PVHS reflection builder (Word .docx). CLAUDE.md hard rule #9.
// New polished header: square PV logo floating BEHIND text (top-left), CENTERED title + subtitle,
// full-width teal rule, Name/Period/Date row, each question a teal-filled bar (white text),
// answer box with a "Type your answer here." placeholder that grows as the student types.
// SEPARATE English and Spanish documents, never bilingual.
// Run: NODE_PATH=$(npm root -g) node tools/build-reflection.js
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, ImageRun, AlignmentType, BorderStyle,
  Table, TableRow, TableCell, WidthType, HeightRule, ShadingType, TabStopType,
  HorizontalPositionRelativeFrom, VerticalPositionRelativeFrom, TextWrappingType,
} = require('docx');

const TEAL = '007474', GRAY = '8A8A8A', BORDER = 'C4C4C4', WHITE = 'FFFFFF';
const CONTENT_W = 10800;              // Letter (12240) minus 0.5in L/R margins (720 each)
const root = path.join(__dirname, '..');
const logo = fs.readFileSync(path.join(root, 'assets/PV_Square_Logo.png'));

// square PV logo, ~1in, floating behind the text in the top-left corner
function headerLogo() {
  return new ImageRun({
    type: 'png', data: logo, transformation: { width: 96, height: 96 },
    floating: {
      horizontalPosition: { relative: HorizontalPositionRelativeFrom.PAGE, offset: 460000 },
      verticalPosition: { relative: VerticalPositionRelativeFrom.PAGE, offset: 430000 },
      allowOverlap: true, behindDocument: true,
      wrap: { type: TextWrappingType.NONE },
    },
    altText: { title: 'PVHS', description: 'Pioneer Valley High School', name: 'PVHS' },
  });
}

// teal-filled question bar (single-cell table, white bold text)
function questionBar(n, text) {
  return new Table({
    width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: [CONTENT_W],
    borders: { top: { style: BorderStyle.NONE }, bottom: { style: BorderStyle.NONE }, left: { style: BorderStyle.NONE }, right: { style: BorderStyle.NONE } },
    rows: [new TableRow({ children: [new TableCell({
      width: { size: CONTENT_W, type: WidthType.DXA },
      shading: { fill: TEAL, type: ShadingType.CLEAR },
      margins: { top: 70, bottom: 70, left: 160, right: 160 },
      children: [new Paragraph({ children: [
        new TextRun({ text: `${n}.  `, bold: true, color: WHITE, size: 23, font: 'Arial' }),
        new TextRun({ text, bold: true, color: WHITE, size: 23, font: 'Arial' }),
      ] })],
    })] })],
  });
}

// bordered answer box with a light placeholder that the student types over
function answerBox(placeholder) {
  const b = { style: BorderStyle.SINGLE, size: 8, color: BORDER };
  return new Table({
    width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: [CONTENT_W],
    rows: [new TableRow({
      height: { value: 1500, rule: HeightRule.ATLEAST },
      children: [new TableCell({
        width: { size: CONTENT_W, type: WidthType.DXA },
        borders: { top: b, bottom: b, left: b, right: b },
        margins: { top: 100, bottom: 100, left: 160, right: 160 },
        children: [new Paragraph({ children: [new TextRun({ text: placeholder, italics: true, color: GRAY, size: 22 })] })],
      })],
    })],
  });
}

function buildDoc(cfg) {
  const children = [
    // Title paragraph (centered) carries the floating logo
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 160, after: 20 },
      children: [headerLogo(), new TextRun({ text: cfg.title, bold: true, color: TEAL, size: 40, font: 'Arial' })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 },
      children: [new TextRun({ text: cfg.subtitle, color: GRAY, size: 20, font: 'Arial' })] }),
    // full-width teal rule
    new Paragraph({ spacing: { after: 160 }, border: { bottom: { style: BorderStyle.SINGLE, size: 18, color: TEAL, space: 2 } }, children: [new TextRun({ text: '', size: 2 })] }),
    // Name / Period / Date row (bold teal, tab stops, thin bottom rule)
    new Paragraph({
      spacing: { after: 40 },
      tabStops: [{ type: TabStopType.LEFT, position: 4200 }, { type: TabStopType.LEFT, position: 8000 }],
      border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: BORDER, space: 6 } },
      children: [
        new TextRun({ text: cfg.nameLabel, bold: true, color: TEAL, size: 22, font: 'Arial' }),
        new TextRun({ text: '\t' + cfg.periodLabel, bold: true, color: TEAL, size: 22, font: 'Arial' }),
        new TextRun({ text: '\t' + cfg.dateLabel, bold: true, color: TEAL, size: 22, font: 'Arial' }),
      ],
    }),
    new Paragraph({ spacing: { before: 100, after: 120 }, children: [new TextRun({ text: cfg.instructions, italics: true, color: GRAY, size: 22, font: 'Arial' })] }),
  ];
  cfg.questions.forEach((q, i) => {
    children.push(questionBar(i + 1, q));
    children.push(new Paragraph({ spacing: { after: 60 }, children: [new TextRun('')] }));
    children.push(answerBox(cfg.placeholder));
    children.push(new Paragraph({ spacing: { after: 160 }, children: [new TextRun('')] }));
  });
  const doc = new Document({
    styles: { default: { document: { run: { font: 'Arial', size: 22, color: '1A1A1A' } } } },
    sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 900, right: 720, bottom: 900, left: 720 } } }, children }],
  });
  return Packer.toBuffer(doc).then((buf) => {
    fs.writeFileSync(path.join(root, 'assets/course-documents', cfg.outfile), buf);
    console.log('wrote', cfg.outfile, (buf.length / 1024).toFixed(0) + ' KB');
  });
}

// ---- shared labels ----
const EN = { nameLabel: 'Name:', periodLabel: 'Period:', dateLabel: 'Date:',
  instructions: 'Take your time and answer in full sentences.', placeholder: 'Type your answer here.' };
const ES = { nameLabel: 'Nombre:', periodLabel: 'Periodo:', dateLabel: 'Fecha:',
  instructions: 'Tómate tu tiempo y responde con oraciones completas.', placeholder: 'Escribe tu respuesta aquí.' };
const PVHS_EN = (course) => `${course} · Pioneer Valley High School · Mr. Silva`;
const PVHS_ES = (course) => `${course} · Pioneer Valley High School · Sr. Silva`;

const DOCS = [
  // Design a Sticker (Digital Arts 1A; doc slug stays Make-Your-Mark): short fill-in frames, 5th-grade reading
  { ...EN, outfile: 'Design-A-Sticker-Reflection-EN.docx', title: 'Design a Sticker: Reflection', subtitle: PVHS_EN('Digital Arts 1A'),
    instructions: 'Answer in a few words or a short sentence. There are no wrong answers.', questions: [
    'What word did you make? Why did you pick it?',
    'What style did you draw? (bubble, script, block, outline, or patterns)',
    'What was the hardest part of making all your letters match?',
    'Does your sticker have a white border so it works on a light AND a dark background?',
    'Which letter is your favorite, and why?',
  ]},
  { ...ES, outfile: 'Design-A-Sticker-Reflection-ES.docx', title: 'Diseña un Sticker: Reflexión', subtitle: PVHS_ES('Arte Digital 1A'),
    instructions: 'Responde con pocas palabras o una oración corta. No hay respuestas incorrectas.', questions: [
    '¿Qué palabra hiciste? ¿Por qué la elegiste?',
    '¿Qué estilo dibujaste? (burbuja, pincel, bloque, contorno o patrones)',
    '¿Qué fue lo más difícil de hacer que todas tus letras combinaran?',
    '¿Tu sticker tiene un borde blanco para que funcione en un fondo claro Y en uno oscuro?',
    '¿Cuál letra es tu favorita y por qué?',
  ]},
  // Self-Portrait (Photography 1A)
  { ...EN, outfile: 'Self-Portrait-Reflection-EN.docx', title: 'Self-Portrait: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'What was your idea for your self-portrait? What were you trying to show about yourself?',
    'How well do you think you executed your idea? What worked?',
    'What was the hardest part (lighting, framing, holding the phone, or the self-timer)?',
    'If you hid part of yourself with objects, how did you keep it recognizable as you?',
    'What would you do differently or better next time?',
  ]},
  { ...ES, outfile: 'Self-Portrait-Reflection-ES.docx', title: 'Autorretrato: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Cuál era tu idea para tu autorretrato? ¿Qué tratabas de mostrar de ti?',
    '¿Qué tan bien crees que lograste tu idea? ¿Qué funcionó?',
    '¿Qué fue lo más difícil (la luz, el encuadre, sostener el teléfono o el temporizador)?',
    'Si tapaste parte de ti con objetos, ¿cómo lo mantuviste reconocible como tú?',
    '¿Qué harías diferente o mejor la próxima vez?',
  ]},
  // Composition Photo Walk (Photography 2A)
  { ...EN, outfile: 'Composition-Photo-Walk-Reflection-EN.docx', title: 'Composition Photo Walk: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'Which composition rule was easiest for you to capture on the walk? Why?',
    'Which rule was the hardest? What made it difficult?',
    'Of your final six images, which one are you most proud of? What makes it strong?',
    'In editing, what one change made the biggest difference to an image?',
    'How did working with your partner help or challenge your process?',
    'What will you do differently on your next photo walk?',
  ]},
  { ...ES, outfile: 'Composition-Photo-Walk-Reflection-ES.docx', title: 'Caminata de Composición: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Cuál regla de composición te fue más fácil de capturar en la caminata? ¿Por qué?',
    '¿Cuál regla fue la más difícil? ¿Qué la hizo difícil?',
    'De tus seis imágenes finales, ¿de cuál estás más orgulloso? ¿Qué la hace fuerte?',
    'En la edición, ¿qué cambio hizo la mayor diferencia en una imagen?',
    '¿Cómo te ayudó o te retó trabajar con tu compañero?',
    '¿Qué harás diferente en tu próxima caminata fotográfica?',
  ]},
  // Off-Camera Flash (Photography 2A)
  { ...EN, outfile: 'Off-Camera-Flash-Reflection-EN.docx', title: 'Off-Camera Flash: Reflection', subtitle: PVHS_EN('Photography 2A'),
    instructions: "Answer all 4 questions in complete sentences. This reflection is about your own experience, not your partner's.", questions: [
    'Compare a natural-light frame and an off-camera-flash frame from your photo walk. What looked different about the background and about your subject in each one?',
    'Walk through your settings for one off-camera-flash portrait. How did you set your ambient exposure for the background, and how did you use the flash to light your subject?',
    'What was the hardest part of using off-camera flash outdoors, and how did you work through it?',
    'Look at your 3 final portraits. Which one is your favorite, and why? What would you change next time to make your off-camera flash look even better?',
  ]},
  { ...ES, outfile: 'Off-Camera-Flash-Reflection-ES.docx', title: 'Flash Fuera de Cámara: Reflexión', subtitle: PVHS_ES('Fotografía 2A'),
    instructions: 'Responde las 4 preguntas en oraciones completas. Esta reflexión es sobre tu propia experiencia, no la de tu compañero.', questions: [
    'Compara un cuadro con luz natural y uno con flash fuera de cámara de tu caminata fotográfica. ¿Qué se veía diferente en el fondo y en tu sujeto en cada uno?',
    'Explica tus ajustes para un retrato con flash fuera de cámara. ¿Cómo ajustaste la exposición del ambiente para el fondo, y cómo usaste el flash para iluminar a tu sujeto?',
    '¿Qué fue lo más difícil de usar el flash fuera de cámara al aire libre, y cómo lo resolviste?',
    'Mira tus 3 retratos finales. ¿Cuál es tu favorito y por qué? ¿Qué cambiarías la próxima vez para que tu flash fuera de cámara se vea aún mejor?',
  ]},
  // Composition Concepts (Photography 1A)
  { ...EN, outfile: 'Composition-Concepts-Reflection-EN.docx', title: 'Composition Concepts: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'Which 3 composition concepts did you choose?',
    'Which one did you enjoy the most, or find easiest to execute? Why?',
    'Which one was the hardest? Why?',
    'What would you do differently next time?',
  ]},
  { ...ES, outfile: 'Composition-Concepts-Reflection-ES.docx', title: 'Conceptos de Composición: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Cuáles 3 conceptos de composición elegiste?',
    '¿Cuál disfrutaste más, o te resultó más fácil de hacer? ¿Por qué?',
    '¿Cuál fue el más difícil? ¿Por qué?',
    '¿Qué harías diferente la próxima vez?',
  ]},
  // Leading Lines Photo Walk (Photography 1A)
  { ...EN, outfile: 'Leading-Lines-Reflection-EN.docx', title: 'Leading Lines Photo Walk: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'Who was your camera partner? Write their full name.',
    'What is a leading line, in your own words? Give one example you found on the walk.',
    'Look at your 6 photos. Which one shows leading lines the best, and what makes it strong?',
    'How did you cull your photos? How did you decide which one was the best of each example?',
    'How did working with your partner help you? Did the two of you find different kinds of lines?',
    'What would you do differently on your next photo walk to find better leading lines?',
  ]},
  { ...ES, outfile: 'Leading-Lines-Reflection-ES.docx', title: 'Caminata de Líneas Guía: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Quién fue tu compañero de cámara? Escribe su nombre completo.',
    '¿Qué es una línea guía, en tus propias palabras? Da un ejemplo que encontraste en la caminata.',
    'Mira tus 6 fotos. ¿Cuál muestra mejor las líneas guía, y qué la hace fuerte?',
    '¿Cómo seleccionaste (cull) tus fotos? ¿Cómo decidiste cuál era la mejor de cada ejemplo?',
    '¿Cómo te ayudó trabajar con tu compañero? ¿Encontraron ustedes diferentes tipos de líneas?',
    '¿Qué harías diferente en tu próxima caminata para encontrar mejores líneas guía?',
  ]},
  // Spell Your Name Photo Walk (Photography 1A + 2A) -- find letters around campus, minimum 4 letters.
  { ...EN, outfile: 'Spell-Your-Name-Reflection-EN.docx', title: 'Spell Your Name: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'Which name did you spell, and how many letters is it? Tell us if it is your first name, your last name, or a nickname.',
    'Where did you find your letters? Name two different things or places you found letters in, like a shadow, a railing, a sign, or a texture.',
    'Look at your final letters. Which letter is your favorite, and what makes it read clearly as that letter?',
    'How did you cull? How did you decide which photo was the best one for each letter?',
    'What was the hardest letter to find or photograph, and how did you solve it?',
    'What would you do differently on your next letter hunt to find stronger letters?',
  ]},
  { ...ES, outfile: 'Spell-Your-Name-Reflection-ES.docx', title: 'Escribe Tu Nombre: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Qué nombre escribiste y de cuántas letras es? Dinos si es tu primer nombre, tu apellido o un apodo.',
    '¿Dónde encontraste tus letras? Nombra dos cosas o lugares distintos donde encontraste letras, como una sombra, un barandal, un letrero o una textura.',
    'Mira tus letras finales. ¿Cuál letra es tu favorita, y qué la hace leerse claramente como esa letra?',
    '¿Cómo seleccionaste (cull)? ¿Cómo decidiste cuál foto era la mejor para cada letra?',
    '¿Cuál fue la letra más difícil de encontrar o fotografiar, y cómo lo resolviste?',
    '¿Qué harías diferente en tu próxima búsqueda de letras para encontrar letras más fuertes?',
  ]},
  { ...EN, outfile: 'Spell-Your-Name-Photo2-Reflection-EN.docx', title: 'Spell Your Name: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'Which name did you spell, and how many letters is it? Tell us if it is your first name, your last name, or a nickname.',
    'In Photography 2 every letter had to appear naturally, with no printed or made letters. Name two of your letters and tell what formed each one: a line, a shape, a shadow, a reflection, or a texture.',
    'Look at your final letters. Which letter is your favorite, and what makes it read clearly as that letter?',
    'How did you cull? How did you decide which photo was the best one for each letter?',
    'What was the hardest letter to find without using a printed letter, and how did you solve it?',
    'How did hunting for natural letters change the way you look at campus?',
  ]},
  { ...ES, outfile: 'Spell-Your-Name-Photo2-Reflection-ES.docx', title: 'Escribe Tu Nombre: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Qué nombre escribiste y de cuántas letras es? Dinos si es tu primer nombre, tu apellido o un apodo.',
    'En Fotografía 2 cada letra tenía que aparecer de forma natural, sin letras impresas ni hechas. Nombra dos de tus letras y di qué formó cada una: una línea, una forma, una sombra, un reflejo o una textura.',
    'Mira tus letras finales. ¿Cuál letra es tu favorita, y qué la hace leerse claramente como esa letra?',
    '¿Cómo seleccionaste (cull)? ¿Cómo decidiste cuál foto era la mejor para cada letra?',
    '¿Cuál fue la letra más difícil de encontrar sin usar una letra impresa, y cómo lo resolviste?',
    '¿Cómo cambió tu forma de ver la escuela el buscar letras naturales?',
  ]},
  // Sketchbook Cover (Digital Arts 1A) -- "medium" gets a plain-language parenthetical
  { ...EN, outfile: 'Sketchbook-Cover-Reflection-EN.docx', title: 'Sketchbook Cover Art: Reflection', subtitle: PVHS_EN('Digital Arts 1A'), questions: [
    'What are the 3 motivational words on your cover?',
    'Which word did you draw in Cooper Black?',
    'Name the 2 typefaces you chose from Adobe Fonts (one for each of your other 2 words).',
    'On the Adobe Fonts website, how can you test and see your own word in a font? Explain the steps.',
    'Which medium or mediums (the tools or materials you used, like pencil, marker, or colored pencil) did you use, and why?',
    'What are you most proud of on your cover?',
  ]},
  { ...ES, outfile: 'Sketchbook-Cover-Reflection-ES.docx', title: 'Arte de la Portada: Reflexión', subtitle: PVHS_ES('Arte Digital 1A'), questions: [
    '¿Cuáles son las 3 palabras motivadoras en tu portada?',
    '¿Cuál palabra dibujaste en Cooper Black?',
    'Nombra los 2 tipos de letra que elegiste de Adobe Fonts (uno para cada una de tus otras 2 palabras).',
    'En el sitio web de Adobe Fonts, ¿cómo puedes probar y ver tu propia palabra en un tipo de letra? Explica los pasos.',
    '¿Cuál medio o medios (las herramientas o materiales que usaste, como lápiz, marcador o lápiz de color) usaste, y por qué?',
    '¿De qué estás más orgulloso en tu portada?',
  ]},
  // Motivational Poster (Digital Arts 1A) - covers the whole process: print poster + mobile wallpaper
  { ...EN, outfile: 'Motivational-Poster-Reflection-EN.docx', title: 'Motivational Poster: Reflection', subtitle: PVHS_EN('Digital Arts 1A'), questions: [
    'Who did you choose for your poster (a real person or a fictional character), and why do they inspire you? What is the real quote you used?',
    'What is the exact name of the font (typeface) you used for your words, and why does it fit your poster?',
    'Walk through how you made the PRINT poster: cutting your subject off their background, blurring the background, and adding your words and colors.',
    'Walk through how you made the MOBILE wallpaper version: what did you change to fit the tall, narrow phone screen?',
    'What was the hardest part of the whole process, and how did you work through it?',
    'What are you most proud of, and what did you enjoy most? (If you did the extra-credit logo, tell us about it.)',
  ]},
  { ...ES, outfile: 'Motivational-Poster-Reflection-ES.docx', title: 'Póster Motivacional: Reflexión', subtitle: PVHS_ES('Arte Digital 1A'), questions: [
    '¿A quién elegiste para tu póster (una persona real o un personaje de ficción), y por qué te inspira? ¿Cuál es la frase real que usaste?',
    '¿Cuál es el nombre exacto del tipo de letra (fuente) que usaste para tus palabras, y por qué queda bien con tu póster?',
    'Explica cómo hiciste el póster para IMPRIMIR: recortar a tu sujeto de su fondo, desenfocar el fondo, y agregar tus palabras y colores.',
    'Explica cómo hiciste la versión de FONDO DE PANTALLA para el teléfono: ¿qué cambiaste para que quedara en la pantalla alta y angosta del teléfono?',
    '¿Cuál fue la parte más difícil de todo el proceso, y cómo la resolviste?',
    '¿De qué estás más orgulloso, y qué disfrutaste más? (Si hiciste el logo de crédito extra, cuéntanos sobre él.)',
  ]},
  // Studio Session / Panther of the Quarter (Photography 2A)
  { ...EN, outfile: 'Studio-Session-Reflection-EN.docx', title: 'Studio Session: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'Who was in your group, and what role did each person play (Photographer, Art Director, or Lighting Assistant)? List your name and your two group members.',
    'What did you think of the studio session process, from start to finish?',
    'Would you have preferred a different role? Explain why or why not.',
    'What part of the project did you enjoy the most?',
    'What was the most challenging part, and how did you handle it?',
    'What, if anything, would you do differently next time?',
    'How did you make your editing decisions? Describe several specific changes you made to your images.',
  ]},
  { ...ES, outfile: 'Studio-Session-Reflection-ES.docx', title: 'Sesión de Estudio: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Quiénes estaban en tu grupo y qué rol tuvo cada uno (Fotógrafo, Director de Arte o Asistente de Iluminación)? Escribe tu nombre y el de tus dos compañeros.',
    '¿Qué te pareció el proceso de la sesión de estudio, de principio a fin?',
    '¿Habrías preferido un rol diferente? Explica por qué sí o por qué no.',
    '¿Qué parte del proyecto disfrutaste más?',
    '¿Cuál fue la parte más difícil, y cómo la resolviste?',
    '¿Qué harías diferente la próxima vez, si acaso algo?',
    '¿Cómo tomaste tus decisiones de edición? Describe varios cambios específicos que hiciste a tus imágenes.',
  ]},
  // Panther of the Quarter Portrait Studio (Photography 2A) -- real-client group studio job for Mr. Movahedi.
  // Roles: Greeter, Honoree Assistant, Lighting Assistant, Photographer. One photographer per group,
  // but all three share the take and each edits + submits their own JPEGs (best waist + best chest per honoree).
  { ...EN, outfile: 'Panther-of-the-Quarter-Reflection-EN.docx', title: 'Panther of the Quarter: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'Who was in your group, and what role did each person play (Greeter, Honoree Assistant, Lighting Assistant, or Photographer)? List your name and your group members.',
    'This was a real job for a real client, Mr. Movahedi. How did that change the way you worked?',
    'Walk through your part of the flow. What did your role do well, and what was the hardest part?',
    'How did your group share the images so each of you could edit your own? What worked, and what would you do differently?',
    'How did you make your editing decisions? Describe several specific changes you made so every honoree looked sharp, evenly lit, and consistent.',
    'What are you most proud of, and what would you do differently for the next Panther of the Quarter session?',
  ]},
  { ...ES, outfile: 'Panther-of-the-Quarter-Reflection-ES.docx', title: 'Panther of the Quarter: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Quiénes estaban en tu grupo y qué rol tuvo cada uno (Recepcionista, Asistente del Homenajeado, Asistente de Iluminación o Fotógrafo)? Escribe tu nombre y el de tus compañeros de grupo.',
    'Este fue un trabajo real para un cliente real, el Sr. Movahedi. ¿Cómo cambió eso tu forma de trabajar?',
    'Explica tu parte del flujo. ¿Qué hizo bien tu rol, y cuál fue la parte más difícil?',
    '¿Cómo compartió tu grupo las imágenes para que cada uno editara las suyas? ¿Qué funcionó, y qué harías diferente?',
    '¿Cómo tomaste tus decisiones de edición? Describe varios cambios específicos que hiciste para que cada homenajeado se viera nítido, bien iluminado y consistente.',
    '¿De qué estás más orgulloso, y qué harías diferente para la próxima sesión de Panther of the Quarter?',
  ]},
  // Spooky Portraits (Photography 1A AND 2A, identical except course) -- planned horror lighting,
  // groups of 3 rotate subject / lighting assistant / camera operator, 3 portraits (change one thing
  // between each), continuous Amaran RGB lights. Group makes 3, each student edits + submits their own.
  { ...EN, outfile: 'Spooky-Portraits-Reflection-EN.docx', title: 'Spooky Portraits: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'What horror lighting look inspired you? Describe one image from your reference folder and what you liked about it.',
    'Pick one of your three portraits. Where was each light, what color was it, and what height did you use? Why did that create the mood you wanted?',
    'What did you change between your three portraits (light position, light height, or color), and how did it change the mood?',
    'What role did each person in your group play (subject, lighting assistant, or camera operator), and how did your group work together?',
    'How did you make your editing choices in Lightroom? Describe a few changes you made.',
    'Which of your three portraits is your favorite, and why? What would you try next time?',
  ]},
  { ...ES, outfile: 'Spooky-Portraits-Reflection-ES.docx', title: 'Retratos de Terror: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Qué estilo de iluminación de terror te inspiró? Describe una imagen de tu carpeta de referencia y qué te gustó de ella.',
    'Elige uno de tus tres retratos. ¿Dónde estaba cada luz, de qué color era y qué altura usaste? ¿Por qué eso creó el ambiente que buscabas?',
    '¿Qué cambiaste entre tus tres retratos (posición de la luz, altura de la luz o color), y cómo cambió el ambiente?',
    '¿Qué rol tuvo cada persona de tu grupo (sujeto, asistente de iluminación u operador de cámara), y cómo trabajaron juntos?',
    '¿Cómo tomaste tus decisiones de edición en Lightroom? Describe algunos cambios que hiciste.',
    '¿Cuál de tus tres retratos es tu favorito, y por qué? ¿Qué probarías la próxima vez?',
  ]},
  { ...EN, outfile: 'Spooky-Portraits-Photo2-Reflection-EN.docx', title: 'Spooky Portraits: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'What horror lighting look inspired you? Describe one image from your reference folder and what you liked about it.',
    'Pick one of your three portraits. Where was each light, what color was it, and what height did you use? Why did that create the mood you wanted?',
    'What did you change between your three portraits (light position, light height, or color), and how did it change the mood?',
    'What role did each person in your group play (subject, lighting assistant, or camera operator), and how did your group work together?',
    'How did you make your editing choices in Lightroom? Describe a few changes you made.',
    'Which of your three portraits is your favorite, and why? What would you try next time?',
  ]},
  { ...ES, outfile: 'Spooky-Portraits-Photo2-Reflection-ES.docx', title: 'Retratos de Terror: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Qué estilo de iluminación de terror te inspiró? Describe una imagen de tu carpeta de referencia y qué te gustó de ella.',
    'Elige uno de tus tres retratos. ¿Dónde estaba cada luz, de qué color era y qué altura usaste? ¿Por qué eso creó el ambiente que buscabas?',
    '¿Qué cambiaste entre tus tres retratos (posición de la luz, altura de la luz o color), y cómo cambió el ambiente?',
    '¿Qué rol tuvo cada persona de tu grupo (sujeto, asistente de iluminación u operador de cámara), y cómo trabajaron juntos?',
    '¿Cómo tomaste tus decisiones de edición en Lightroom? Describe algunos cambios que hiciste.',
    '¿Cuál de tus tres retratos es tu favorito, y por qué? ¿Qué probarías la próxima vez?',
  ]},
  // Monochromatic Photography (Photography 1A + 2A): campus black-and-white photo walk. Solo work.
  // Photo 1 delivers 4 edited B&W JPGs, Photo 2 delivers 8. Reflection content is shared; only the
  // course subtitle differs (Photo2 variant).
  { ...EN, outfile: 'Monochromatic-Photography-Reflection-EN.docx', title: 'Monochromatic Photography: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'What did you look for on your campus walk: light, shadow, line, texture, or negative space? Give one example you found.',
    'How did black and white change what you saw? What did you notice that color would have hidden?',
    'Pick your best photo. What is the subject, and what makes it strong without color?',
    'Talk about the tonal range of your best photo: where are the darkest darks, the brightest brights, and the grays between?',
    'How did you edit your photos in Lightroom to finish them in black and white? Describe a few changes you made.',
    'What would you do differently on your next black-and-white walk?',
  ]},
  { ...ES, outfile: 'Monochromatic-Photography-Reflection-ES.docx', title: 'Fotografía Monocromática: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Qué buscaste en tu caminata por la escuela: luz, sombra, línea, textura o espacio negativo? Da un ejemplo que encontraste.',
    '¿Cómo cambió el blanco y negro lo que veías? ¿Qué notaste que el color habría escondido?',
    'Elige tu mejor foto. ¿Cuál es el tema y qué la hace fuerte sin color?',
    'Habla del rango tonal de tu mejor foto: ¿dónde están los más oscuros, los más claros y los grises de en medio?',
    '¿Cómo editaste tus fotos en Lightroom para terminarlas en blanco y negro? Describe algunos cambios que hiciste.',
    '¿Qué harías diferente en tu próxima caminata en blanco y negro?',
  ]},
  { ...EN, outfile: 'Monochromatic-Photography-Photo2-Reflection-EN.docx', title: 'Monochromatic Photography: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'What did you look for on your campus walk: light, shadow, line, texture, or negative space? Give one example you found.',
    'How did black and white change what you saw? What did you notice that color would have hidden?',
    'Pick your best photo. What is the subject, and what makes it strong without color?',
    'Talk about the tonal range of your best photo: where are the darkest darks, the brightest brights, and the grays between?',
    'How did you edit your photos in Lightroom to finish them in black and white? Describe a few changes you made.',
    'What would you do differently on your next black-and-white walk?',
  ]},
  { ...ES, outfile: 'Monochromatic-Photography-Photo2-Reflection-ES.docx', title: 'Fotografía Monocromática: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Qué buscaste en tu caminata por la escuela: luz, sombra, línea, textura o espacio negativo? Da un ejemplo que encontraste.',
    '¿Cómo cambió el blanco y negro lo que veías? ¿Qué notaste que el color habría escondido?',
    'Elige tu mejor foto. ¿Cuál es el tema y qué la hace fuerte sin color?',
    'Habla del rango tonal de tu mejor foto: ¿dónde están los más oscuros, los más claros y los grises de en medio?',
    '¿Cómo editaste tus fotos en Lightroom para terminarlas en blanco y negro? Describe algunos cambios que hiciste.',
    '¿Qué harías diferente en tu próxima caminata en blanco y negro?',
  ]},
  // Build Your Own Preset (Photography 2A)
  { ...EN, outfile: 'Build-Your-Own-Preset-Reflection-EN.docx', title: 'Build Your Own Preset: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'What series did you choose (natural light portraits, close-ups of flowers, architecture, or something else), and why did you pick it?',
    'Describe the look you built with your preset. Which settings did you change the most (White Balance, Exposure, Contrast, HSL), and what feeling were you going for?',
    'How well did your preset work when you synced it across all your photos? Which photos still needed extra fine-tuning after the sync, and why?',
    'A preset saves you time. When would you use this same preset again on a future project?',
    'What was the hardest part of building or applying your preset, and how did you handle it?',
    'What would you do differently next time to make your series look more consistent?',
  ]},
  { ...ES, outfile: 'Build-Your-Own-Preset-Reflection-ES.docx', title: 'Crea Tu Propio Preset: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Qué serie elegiste (retratos con luz natural, primeros planos de flores, arquitectura u otra cosa), y por qué la escogiste?',
    'Describe el estilo que creaste con tu preset. ¿Qué ajustes cambiaste más (Balance de Blancos, Exposición, Contraste, HSL), y qué sensación buscabas?',
    '¿Qué tan bien funcionó tu preset cuando lo sincronizaste en todas tus fotos? ¿Cuáles fotos aún necesitaron ajustes extra después de sincronizar, y por qué?',
    'Un preset te ahorra tiempo. ¿Cuándo volverías a usar este mismo preset en un proyecto futuro?',
    '¿Cuál fue la parte más difícil de crear o aplicar tu preset, y cómo la resolviste?',
    '¿Qué harías diferente la próxima vez para que tu serie se vea más consistente?',
  ]},
  // Image Series Photo Walk (Photography 1A)
  { ...EN, outfile: 'Image-Series-Reflection-EN.docx', title: 'Image Series Photo Walk: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'What was your series about (circles, shapes, colors, textures, reflections, or your own idea), and how do your photos feel like a family of images?',
    'How did offloading to OneDrive and importing into Lightroom Classic go? Was anything tricky?',
    'Which 6 photos did you keep, and why did you choose those over the others?',
    'What light edits did you make (exposure, highlights, shadows, color temperature), and how did they help your series?',
    'What was the hardest part of this project, and how did you handle it?',
    'What would you do differently next time to make your series feel more cohesive?',
  ]},
  { ...ES, outfile: 'Image-Series-Reflection-ES.docx', title: 'Caminata de Serie de Imágenes: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿De qué trató tu serie (círculos, formas, colores, texturas, reflejos o tu propia idea), y cómo se sienten tus fotos como una familia de imágenes?',
    '¿Cómo te fue al descargar a OneDrive e importar a Lightroom Classic? ¿Hubo algo difícil?',
    '¿Cuáles 6 fotos guardaste, y por qué elegiste esas y no las demás?',
    '¿Qué ediciones ligeras hiciste (exposición, luces, sombras, temperatura de color), y cómo ayudaron a tu serie?',
    '¿Cuál fue la parte más difícil de este proyecto, y cómo la resolviste?',
    '¿Qué harías diferente la próxima vez para que tu serie se sienta más cohesiva?',
  ]},
  // YouTube Thumbnail (Digital Arts 1A) -- reflection on the student's OWN thumbnail (Live Stream Graphic module, step 4)
  { ...EN, outfile: 'Live-Stream-Graphic-Reflection-EN.docx', title: 'YouTube Thumbnail: Reflection', subtitle: PVHS_EN('Digital Arts 1A'), questions: [
    'What is your YouTube thumbnail for? Name the channel or video and tell what it is about.',
    'What thumbnails did you save as inspiration, and what did you like about them?',
    'Walk through how you designed your own thumbnail. Which Photoshop skills from the warm-up did you use (layers, type, selections, color, blending)?',
    'A good thumbnail grabs attention and reads clearly even when it is small. How does yours do that?',
    'What are you most proud of in your thumbnail, and what would you change to make it better next time?',
  ]},
  { ...ES, outfile: 'Live-Stream-Graphic-Reflection-ES.docx', title: 'Miniatura de YouTube: Reflexión', subtitle: PVHS_ES('Arte Digital 1A'), questions: [
    '¿Para qué es tu miniatura de YouTube? Nombra el canal o el video y di de qué trata.',
    '¿Qué miniaturas guardaste como inspiración, y qué te gustó de ellas?',
    'Explica cómo diseñaste tu propia miniatura. ¿Cuáles habilidades de Photoshop del calentamiento usaste (capas, texto, selecciones, color, fusión)?',
    'Una buena miniatura llama la atención y se entiende clara aunque sea pequeña. ¿Cómo lo logra la tuya?',
    '¿De qué estás más orgulloso en tu miniatura, y qué cambiarías para mejorarla la próxima vez?',
  ]},
  // Lightroom Editing (Photography 1A) -- Develop Basics: crop, edit, cull, contact sheet, export
  { ...EN, outfile: 'Lightroom-Editing-Reflection-EN.docx', title: 'Lightroom Editing: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'Where did the photos you edited come from: images you had already captured, or new photos you took for this project? What are they of?',
    'How did importing your photos into Lightroom Classic and organizing them go? Was anything tricky?',
    'When you cropped, did you keep the original ratio or use a standard frame size like 4x6, 5x7, 8x10, 11x14, or 24x36? Which crops did you choose, and why? Remember: no made-up sizes.',
    'What Develop edits did you make (camera profile, white balance, exposure, highlights and shadows, whites and blacks, presence), and how did they improve your photos?',
    'How did you cull to your best 6 using the 5-star rating, and why did you keep those over the others?',
    'What are you most proud of in your final 6, and what would you do differently next time?',
  ]},
  { ...ES, outfile: 'Lightroom-Editing-Reflection-ES.docx', title: 'Edición en Lightroom: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿De dónde salieron las fotos que editaste: imágenes que ya habías capturado, o fotos nuevas que tomaste para este proyecto? ¿De qué son?',
    '¿Cómo te fue al importar tus fotos a Lightroom Classic y organizarlas? ¿Hubo algo difícil?',
    'Cuando recortaste, ¿mantuviste la proporción original o usaste un tamaño de marco estándar como 4x6, 5x7, 8x10, 11x14 o 24x36? ¿Qué recortes elegiste, y por qué? Recuerda: nada de tamaños inventados.',
    '¿Qué ediciones del módulo Revelar hiciste (perfil de cámara, balance de blancos, exposición, luces y sombras, blancos y negros, presencia), y cómo mejoraron tus fotos?',
    '¿Cómo elegiste (cull) tus mejores 6 usando la calificación de 5 estrellas, y por qué guardaste esas y no las demás?',
    '¿De qué estás más orgulloso en tus 6 finales, y qué harías diferente la próxima vez?',
  ]},
  { ...EN, outfile: 'Tiny-Things-Reflection-EN.docx', title: 'Tiny Things: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'Which tiny thing was your favorite to photograph, and why?',
    'What is something small you usually walk past that you really noticed this weekend?',
    'What would be a cool photo challenge to try next weekend with your own device? Pitch your idea.',
  ]},
  { ...ES, outfile: 'Tiny-Things-Reflection-ES.docx', title: 'Cosas Pequeñas: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Cuál cosa pequeña fue tu favorita para fotografiar, y por qué?',
    '¿Qué es algo pequeño que normalmente pasas por alto y que de verdad notaste este fin de semana?',
    '¿Qué sería un reto de fotos genial para probar el próximo fin de semana con tu propio dispositivo? Propon tu idea.',
  ]},
  // Photo 2A clone of Tiny Things: identical questions, course-correct subtitle.
  { ...EN, outfile: 'Tiny-Things-Photo2-Reflection-EN.docx', title: 'Tiny Things: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'Which tiny thing was your favorite to photograph, and why?',
    'What is something small you usually walk past that you really noticed this weekend?',
    'What would be a cool photo challenge to try next weekend with your own device? Pitch your idea.',
  ]},
  { ...ES, outfile: 'Tiny-Things-Photo2-Reflection-ES.docx', title: 'Cosas Pequeñas: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Cuál cosa pequeña fue tu favorita para fotografiar, y por qué?',
    '¿Qué es algo pequeño que normalmente pasas por alto y que de verdad notaste este fin de semana?',
    '¿Qué sería un reto de fotos genial para probar el próximo fin de semana con tu propio dispositivo? Propon tu idea.',
  ]},
  // Balloon Pop (Photography 1A) -- simple: worked / did not work / do better / idea for another outdoor activity.
  { ...EN, outfile: 'Balloon-Pop-Reflection-EN.docx', title: 'Balloon Pop: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'What worked well during the balloon pop?',
    'What did not work, or what was hard?',
    'What would you do better next time?',
    'Share any feedback or an idea for another outdoor photography activity we could try as a class.',
  ]},
  { ...ES, outfile: 'Balloon-Pop-Reflection-ES.docx', title: 'Globo de Agua: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Qué funcionó bien durante el globo de agua?',
    '¿Qué no funcionó, o qué fue difícil?',
    '¿Qué harías mejor la próxima vez?',
    'Comparte cualquier comentario o una idea para otra actividad de fotografía al aire libre que podamos probar como clase.',
  ]},
  // Photo 2A clone of Balloon Pop: identical questions, course-correct subtitle.
  { ...EN, outfile: 'Balloon-Pop-Photo2-Reflection-EN.docx', title: 'Balloon Pop: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'What worked well during the balloon pop?',
    'What did not work, or what was hard?',
    'What would you do better next time?',
    'Share any feedback or an idea for another outdoor photography activity we could try as a class.',
  ]},
  { ...ES, outfile: 'Balloon-Pop-Photo2-Reflection-ES.docx', title: 'Globo de Agua: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Qué funcionó bien durante el globo de agua?',
    '¿Qué no funcionó, o qué fue difícil?',
    '¿Qué harías mejor la próxima vez?',
    'Comparte cualquier comentario o una idea para otra actividad de fotografía al aire libre que podamos probar como clase.',
  ]},
  // Elements of Art: Character Design (Digital Arts 1A) -- looking ahead to Form and Color.
  { ...EN, outfile: 'Elements-of-Art-Reflection-EN.docx', title: 'Character Design: Reflection', subtitle: PVHS_EN('Digital Arts 1A'), questions: [
    'What will you add to your character next to make it stronger?',
    'What colors would you add, and where? Why those colors? (Color)',
    'How could you add Form so your character looks 3D instead of flat? (Form)',
    'What textures are missing, and where would you add them? (Texture)',
  ]},
  { ...ES, outfile: 'Elements-of-Art-Reflection-ES.docx', title: 'Diseño de Personaje: Reflexión', subtitle: PVHS_ES('Arte Digital 1A'), questions: [
    '¿Qué le agregarías a tu personaje para hacerlo más fuerte?',
    '¿Qué colores le agregarías y dónde? ¿Por qué esos colores? (Color)',
    '¿Cómo podrías agregar Forma para que tu personaje se vea en 3D y no plano? (Forma)',
    '¿Qué texturas le faltan y dónde las agregarías? (Textura)',
  ]},
  // Character Design, Form & Color (Digital Arts 1A, Module 07) -- redraw the SAME original character
  // from Module 06, now adding Form and Color (4 elements total: line, shape, form, color).
  { ...EN, outfile: 'Character-Design-Form-Color-Reflection-EN.docx', title: 'Character Design, Form & Color: Reflection', subtitle: PVHS_EN('Digital Arts 1A'), questions: [
    'What did you name your character, and what makes it your own original idea (not a copy of one that already exists)?',
    'Where did you add Form to make your character look 3D instead of flat, and how did you shade it? (Form)',
    'What colors did you choose, and where did you put them? Why those colors? (Color)',
    'How is this new version stronger than your first line-and-shape drawing? What element would you add next?',
  ]},
  { ...ES, outfile: 'Character-Design-Form-Color-Reflection-ES.docx', title: 'Diseño de Personaje, Forma y Color: Reflexión', subtitle: PVHS_ES('Arte Digital 1A'), questions: [
    '¿Cómo nombraste a tu personaje, y qué lo hace tu propia idea original (no una copia de uno que ya existe)?',
    '¿Dónde le agregaste Forma para que se vea en 3D y no plano, y cómo lo sombreaste? (Forma)',
    '¿Qué colores elegiste, y dónde los pusiste? ¿Por qué esos colores? (Color)',
    '¿Cómo es esta nueva versión más fuerte que tu primer dibujo de líneas y formas? ¿Qué elemento le agregarías después?',
  ]},
  // Aperture Portrait (Photography 1A) -- balancing exposure across f/8, f/4, f/2; JPG capture.
  { ...EN, outfile: 'Aperture-Portrait-Reflection-EN.docx', title: 'Aperture Portrait: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'How did you balance your exposure at each f-stop? Tell how you used the shutter to move the light meter to balanced.',
    'What was the hardest part of balancing your exposure, and how did you work through it?',
    'What did you notice about the background as you opened up from f/8 to f/2? Where did your subject separate from the background the most?',
    'Which aperture did you like best, f/8, f/4, or f/2, and why?',
  ]},
  { ...ES, outfile: 'Aperture-Portrait-Reflection-ES.docx', title: 'Retrato de Apertura: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Cómo equilibraste tu exposición en cada número f? Cuenta cómo usaste el obturador para mover el exposímetro a equilibrado.',
    '¿Cuál fue la parte más difícil de equilibrar tu exposición, y cómo la resolviste?',
    '¿Qué notaste en el fondo al abrir de f/8 a f/2? ¿Dónde se separó más tu sujeto del fondo?',
    '¿Cuál apertura te gustó más, f/8, f/4 o f/2, y por qué?',
  ]},
  // Aperture Portrait (Photography 2A) -- RAW + running/refining your preset from Module 04.
  { ...EN, outfile: 'Aperture-Portrait-Photo2-Reflection-EN.docx', title: 'Aperture Portrait: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'Did the preset you built earlier work for this session? Answer yes or no.',
    'If it did not work, why not? Was the lighting scenario too different from where you first built it?',
    'What did you change or refine in your preset for these portraits, or did you start a new one? What is better now?',
    'How did you balance your exposure at each f-stop, and which aperture did you like best, f/8, f/4, or f/2? Why?',
  ]},
  { ...ES, outfile: 'Aperture-Portrait-Photo2-Reflection-ES.docx', title: 'Retrato de Apertura: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿El preset que construiste antes funcionó para esta sesión? Responde sí o no.',
    'Si no funcionó, ¿por qué? ¿La luz era muy diferente de donde lo construiste al principio?',
    '¿Qué cambiaste o refinaste en tu preset para estos retratos, o empezaste uno nuevo? ¿Qué está mejor ahora?',
    '¿Cómo equilibraste tu exposición en cada número f, y cuál apertura te gustó más, f/8, f/4 o f/2? ¿Por qué?',
  ]},

  // Exposure Balance (Photography 1A = Module 09, Photography 2A = Module 08) -- same JPG exposure exercise both courses.
  { ...EN, outfile: 'Exposure-Balance-Reflection-EN.docx', title: 'Exposure Balance: Reflection', subtitle: PVHS_EN('Photography 1A'), questions: [
    'How did you balance your exposure at each f-stop? Tell how you used your shutter and ISO to keep the light meter between -1 and +1.',
    'When did you have to raise your ISO, and why? When could you keep it at its lowest?',
    'What did you notice about the background and depth of field as you opened up from f/22 to f/1.8?',
    'Which f-stop gave you the look you liked best, and why?',
  ]},
  { ...ES, outfile: 'Exposure-Balance-Reflection-ES.docx', title: 'Balance de Exposición: Reflexión', subtitle: PVHS_ES('Fotografía 1A'), questions: [
    '¿Cómo equilibraste tu exposición en cada número f? Cuenta cómo usaste el obturador y el ISO para mantener el exposímetro entre -1 y +1.',
    '¿Cuándo tuviste que subir el ISO y por qué? ¿Cuándo pudiste dejarlo en lo más bajo?',
    '¿Qué notaste en el fondo y en la profundidad de campo al abrir de f/22 a f/1.8?',
    '¿Qué número f te dio el estilo que más te gustó, y por qué?',
  ]},
  { ...EN, outfile: 'Exposure-Balance-Photo2-Reflection-EN.docx', title: 'Exposure Balance: Reflection', subtitle: PVHS_EN('Photography 2A'), questions: [
    'How did you balance your exposure at each f-stop? Tell how you used your shutter and ISO to keep the light meter between -1 and +1.',
    'When did you have to raise your ISO, and why? When could you keep it at its lowest?',
    'What did you notice about the background and depth of field as you opened up from f/22 to f/1.8?',
    'Which f-stop gave you the look you liked best, and why?',
  ]},
  { ...ES, outfile: 'Exposure-Balance-Photo2-Reflection-ES.docx', title: 'Balance de Exposición: Reflexión', subtitle: PVHS_ES('Fotografía 2A'), questions: [
    '¿Cómo equilibraste tu exposición en cada número f? Cuenta cómo usaste el obturador y el ISO para mantener el exposímetro entre -1 y +1.',
    '¿Cuándo tuviste que subir el ISO y por qué? ¿Cuándo pudiste dejarlo en lo más bajo?',
    '¿Qué notaste en el fondo y en la profundidad de campo al abrir de f/22 a f/1.8?',
    '¿Qué número f te dio el estilo que más te gustó, y por qué?',
  ]},
  // Mystery Item (Photography 1A + 2A): 2-student group, one shared camera, product-style photo of a
  // surprise object. One shared reflection for both courses (neutral 'Photography' subtitle).
  { ...EN, outfile: 'Mystery-Item-Reflection-EN.docx', title: 'Mystery Item: Reflection', subtitle: PVHS_EN('Photography'),
    instructions: 'Write your own reflection in full sentences. You worked with a partner, but this is about your own photos and your own choices.', questions: [
      'Your Idea: What approach did you choose for your mystery item, and why did it fit the object?',
      'Your Process: How did you photograph your item? Talk about your angles, your light, and your Manual settings (your f-stop, shutter, and ISO).',
      'Sharing the Camera: You shared one camera with your partner. How did you take turns and keep your own photos separate from your partner’s?',
      'What Worked: What are you most proud of in your final photo, and why does it work?',
      'What Was Hard: What was the hardest part of working with a surprise object, and how did you handle it?',
      'Like a Pro: How is what you did the same as what a real product photographer does on the job?',
    ] },
  { ...ES, outfile: 'Mystery-Item-Reflection-ES.docx', title: 'Objeto Misterioso: Reflexión', subtitle: PVHS_ES('Fotografía'),
    instructions: 'Escribe tu propia reflexión en oraciones completas. Trabajaste con un compañero, pero esto es sobre tus propias fotos y tus propias decisiones.', questions: [
      'Tu Idea: ¿Qué enfoque elegiste para tu objeto misterioso y por qué le quedó bien al objeto?',
      'Tu Proceso: ¿Cómo fotografiaste tu objeto? Habla de tus ángulos, tu luz y tus ajustes en Manual (tu número f, obturador e ISO).',
      'Compartir la Cámara: Compartiste una cámara con tu compañero. ¿Cómo tomaron turnos y mantuviste tus fotos separadas de las de tu compañero?',
      'Qué Funcionó: ¿De qué estás más orgulloso en tu foto final y por qué funciona?',
      'Qué Fue Difícil: ¿Cuál fue la parte más difícil de trabajar con un objeto sorpresa y cómo la resolviste?',
      'Como un Profesional: ¿En qué se parece lo que hiciste a lo que hace un fotógrafo de producto en su trabajo?',
    ] },

  // Blind Roll (Photography 2A, Period 4): film-style photo walk, screen taped shut, dice-picked
  // concepts, partners share one camera, RAW only. Delivered as Pages docs.
  { ...EN, outfile: 'Blind-Roll-Reflection-EN.docx', title: 'Blind Roll: Reflection', subtitle: PVHS_EN('Photography 2A'),
    instructions: 'Write in full sentences. Be honest. There are no wrong answers.', questions: [
      'No Screen: How did it feel to capture with only the viewfinder and no screen?',
      'Your Concepts: Which three concepts did the dice give you? Which one was easiest, and which was hardest?',
      'The Light Meter: Tell about one frame where you went brighter or darker on purpose. Why did you do it?',
      'Your First Look: What surprised you most when you saw your 24 frames for the first time?',
      'Working Together: How did you and your partner help each other on the walk?',
      'Like Film: What did this teach you about planning a photo before you press the shutter button?',
    ] },
  { ...ES, outfile: 'Blind-Roll-Reflection-ES.docx', title: 'Tiro a Ciegas: Reflexión', subtitle: PVHS_ES('Fotografía 2A'),
    instructions: 'Escribe en oraciones completas. Sé honesto. No hay respuestas incorrectas.', questions: [
      'Sin Pantalla: ¿Cómo se sintió capturar solo con el visor y sin pantalla?',
      'Tus Conceptos: ¿Qué tres conceptos te dieron los dados? ¿Cuál fue el más fácil y cuál el más difícil?',
      'El Medidor de Luz: Cuenta de una foto donde subiste o bajaste la exposición a propósito. ¿Por qué lo hiciste?',
      'Tu Primera Mirada: ¿Qué te sorprendió más al ver tus 24 fotos por primera vez?',
      'Trabajo en Equipo: ¿Cómo se ayudaron tú y tu compañero en la caminata?',
      'Como Película: ¿Qué te enseñó esto sobre planear una foto antes de presionar el botón del obturador?',
    ] },
  { ...EN, outfile: 'Panorama-Reflection-EN.docx', title: 'Panorama: Reflection', subtitle: PVHS_EN('Photography 1A'),
    instructions: 'Write in full sentences. Be honest. There are no wrong answers.', questions: [
      'Your Two Places: Where did you make your two best panoramas? Why did you pick those places?',
      'The Pan: How did you move the camera from left to right so the five frames overlapped?',
      'Camera Operator and Grip: What was your job in each role? Which role did you like more, and why?',
      'The Merge: What happened when Lightroom stitched your frames? Did any panorama not merge? What do you think went wrong?',
      'Your Best Panorama: What makes it your strongest one? Think about the view, the light, and how sharp it is.',
      'Next Time: What would you do differently on your next panorama?',
    ] },
  { ...ES, outfile: 'Panorama-Reflection-ES.docx', title: 'Panorámica: Reflexión', subtitle: PVHS_ES('Fotografía 1A'),
    instructions: 'Escribe en oraciones completas. Sé honesto. No hay respuestas incorrectas.', questions: [
      'Tus Dos Lugares: ¿Dónde hiciste tus dos mejores panorámicas? ¿Por qué elegiste esos lugares?',
      'El Paneo: ¿Cómo moviste la cámara de izquierda a derecha para que las cinco fotos se traslaparan?',
      'Operador de Cámara y Grip: ¿Cuál fue tu trabajo en cada rol? ¿Cuál rol te gustó más y por qué?',
      'La Unión: ¿Qué pasó cuando Lightroom unió tus fotos? ¿Alguna panorámica no se unió? ¿Qué crees que salió mal?',
      'Tu Mejor Panorámica: ¿Qué la hace la más fuerte? Piensa en la vista, la luz y qué tan nítida está.',
      'La Próxima Vez: ¿Qué harías diferente en tu próxima panorámica?',
    ] },
];

(async () => { const ONLY = process.env.ONLY; for (const d of DOCS) if (!ONLY || d.outfile.startsWith(ONLY)) await buildDoc(d); })();
