#!/usr/bin/env python3
"""Generate the MRC Digital Arts 1A "Magazine Cover" module (English).
Five Canvas pages on the locked Angular Gradient Framework (orange
#c95201), lead character Julian:

  1 overview               magcover-overview.html
  2 step01 plan            magcover-step01-plan.html
  3 step02 capture (RAW)   magcover-step02-capture.html
  4 step03 design (PS)     magcover-step03-design.html
  5 step04 reflection      magcover-step04-reflection.html

Students design a real-looking agriculture magazine cover (Successful
Farming, Progressive Farmer, or Farm Journal) featuring the MRC campus.
Project folder + logos are supplied by the teacher (button no-link for
now). Image slots are placeholders with hyper-real generation prompts.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from silva_framework import ban_check  # shared guard: em dashes + banned violence words

OUT = os.path.join(os.path.dirname(__file__), '..', 'curriculum', 'mrc')
RAWBASE = 'https://www.creativesilva.com/'
IMG = RAWBASE + 'assets/mrc/images/'
ZIP_URL = RAWBASE + 'assets/mrc/handouts/Movie_Poster_Project.zip'

FRAME = 'border:2px solid transparent;border-image:linear-gradient(135deg,#c95201 0%,rgba(201,82,1,0.08) 100%) 1;'
CARD_BG = 'background:linear-gradient(180deg,rgba(201,82,1,0.10) 0%,rgba(201,82,1,0.03) 100%);'
WEDGE = 'background:linear-gradient(135deg,rgba(201,82,1,0.20) 0%,rgba(201,82,1,0.20) 8%,rgba(0,0,0,0.40) 8%,rgba(0,0,0,0.40) 100%);'

def chip(label):
    return ('<div style="display:inline-block;background:rgba(0,0,0,0.40);border-left:3px solid #c95201;'
            'padding:5px 12px 5px 10px;font-family:Arial,sans-serif;font-size:10pt;letter-spacing:0.22em;'
            'color:#eda268;text-transform:uppercase;margin-bottom:12px;"><strong>%s</strong></div>' % label)

def tb(title):
    return ('<div style="font-size:22pt;color:#ffffff;line-height:1.15;margin-bottom:10px;"><strong>%s</strong></div>'
            '<div style="height:2px;background:#c95201;width:60px;margin-bottom:20px;"></div>' % title)

def para(text):
    return ('<div style="font-size:14pt;line-height:1.78;color:rgba(255,255,255,0.88);margin-bottom:14px;">%s</div>'
            % text)

def ilink(href, label):
    return ('<a href="%s" style="color:#eda268;text-decoration:underline;"><strong>%s &rarr;</strong></a>'
            % (href, label))

def refimg(src, alt):
    # small reference cover thumbnail inside a magazine tile
    return ('<img src="%s" alt="%s" style="display:block;width:150px;height:auto;margin:0 auto 12px;%s" />'
            % (src, alt, FRAME))

def videothumb(href, src, alt):
    # small clickable video thumbnail, floated right (Canvas-safe: anchor wraps an inline img)
    return ('<div style="float:right;width:34%%;min-width:200px;margin:0 0 14px 24px;text-align:center;">'
            '<a class="inline_disabled" href="%s" target="_blank" rel="noopener"><img src="%s" alt="%s" '
            'style="display:block;width:100%%;%s" /></a>'
            '<div style="font-size:8.5pt;letter-spacing:0.16em;text-transform:uppercase;color:#eda268;'
            'margin-top:8px;font-family:Arial,sans-serif;"><strong>&#9658; Watch on YouTube</strong></div></div>'
            % (href, src, alt, FRAME))

def floatimg(src, alt):
    return ('<img src="%s" alt="%s" style="float:right;width:42%%;min-width:240px;margin:0 0 18px 26px;%s" />'
            % (src, alt, FRAME))

def headerimg(src, alt):
    return ('<img src="%s" alt="%s" style="width:100%%;display:block;margin-bottom:24px;%s" />'
            % (src, alt, FRAME))

def imgfull(src, alt, caption):
    return ('<img src="%s" alt="%s" style="width:100%%;display:block;margin:6px 0 8px;%s" />'
            '<div style="font-size:9pt;letter-spacing:0.14em;text-transform:uppercase;color:rgba(255,255,255,0.55);'
            'text-align:center;margin-bottom:6px;font-family:Arial,sans-serif;"><strong>%s</strong></div>'
            % (src, alt, FRAME, caption))

def ph(desc):
    return ('<div style="background:linear-gradient(135deg,rgba(201,82,1,0.12) 0%,rgba(0,0,0,0.45) 100%);'
            'border:2px solid transparent;border-image:linear-gradient(135deg,#c95201 0%,rgba(201,82,1,0.08) 100%) 1;'
            'padding:26px 22px;text-align:center;float:right;width:42%;min-width:240px;margin:0 0 18px 26px;">'
            '<div style="font-size:10pt;letter-spacing:0.22em;text-transform:uppercase;color:#eda268;margin-bottom:10px;">'
            '<strong>Image Placeholder</strong></div>'
            '<div style="font-size:11.5pt;line-height:1.6;color:rgba(255,255,255,0.66);font-style:italic;">'
            + desc + '</div></div>')

def headerph(desc):
    return ('<div style="background:linear-gradient(135deg,rgba(201,82,1,0.12) 0%,rgba(0,0,0,0.45) 100%);'
            'border:2px solid transparent;border-image:linear-gradient(135deg,#c95201 0%,rgba(201,82,1,0.08) 100%) 1;'
            'padding:46px 30px;text-align:center;margin-bottom:24px;">'
            '<div style="font-size:10pt;letter-spacing:0.22em;text-transform:uppercase;color:#eda268;margin-bottom:10px;">'
            '<strong>Header Image Placeholder &bull; 16:6 Ultra-Wide</strong></div>'
            '<div style="font-size:12pt;line-height:1.6;color:rgba(255,255,255,0.66);font-style:italic;max-width:780px;margin:0 auto;">'
            + desc + '</div></div>')

def card(label, title, body, floatel=''):
    return ('<div style="%s%spadding:30px;margin-bottom:24px;position:relative;overflow:hidden;">'
            '<div style="height:4px;background:#c95201;margin:-30px -30px 24px -30px;"></div>'
            '%s%s%s%s</div>' % (CARD_BG, FRAME, chip(label), tb(title), floatel, body))

def tile(eyebrow, title, body):
    return ('<div style="%sborder:1px solid transparent;border-image:linear-gradient(135deg,#c95201 0%%,'
            'rgba(201,82,1,0.08) 100%%) 1;padding:20px 22px 24px;position:relative;overflow:hidden;">'
            '<div style="height:3px;background:#c95201;margin:-20px -22px 12px -22px;"></div>'
            '<div style="font-size:9pt;letter-spacing:0.22em;color:#eda268;text-transform:uppercase;margin-bottom:8px;">'
            '<strong>%s</strong></div>'
            '<div style="font-size:16pt;color:#ffffff;line-height:1.15;margin-bottom:8px;"><strong>%s</strong></div>'
            '<div style="height:2px;background:#c95201;width:32px;margin-bottom:10px;"></div>'
            '<div style="font-size:13pt;line-height:1.55;color:rgba(255,255,255,0.84);">%s</div></div>'
            % (WEDGE, eyebrow, title, body))

def notecard(eyebrow, title, body):
    return ('<div style="%sborder:1px solid transparent;border-image:linear-gradient(135deg,#c95201 0%%,'
            'rgba(201,82,1,0.08) 100%%) 1;padding:20px 22px 24px;position:relative;overflow:hidden;margin:4px 0 14px;">'
            '<div style="height:3px;background:#c95201;margin:-20px -22px 12px -22px;"></div>'
            '<div style="font-size:9pt;letter-spacing:0.22em;color:#eda268;text-transform:uppercase;margin-bottom:8px;">'
            '<strong>%s</strong></div>'
            '<div style="font-size:16pt;color:#ffffff;line-height:1.15;margin-bottom:8px;"><strong>%s</strong></div>'
            '<div style="height:2px;background:#c95201;width:32px;margin-bottom:10px;"></div>'
            '<div style="font-size:13pt;line-height:1.55;color:rgba(255,255,255,0.84);">%s</div></div>'
            % (WEDGE, eyebrow, title, body))

def scrollrow(tiles, hint='&laquo; drag or swipe for more &raquo;'):
    inner = ''.join(tiles)
    return ('<div style="display:grid;grid-auto-flow:column;grid-auto-columns:minmax(255px,1fr);overflow-x:auto;'
            'gap:14px;padding-bottom:8px;-webkit-overflow-scrolling:touch;">%s</div>'
            '<div style="text-align:center;font-size:8pt;color:rgba(201,82,1,0.65);letter-spacing:0.22em;'
            'text-transform:uppercase;margin-top:14px;font-family:Arial,sans-serif;"><strong>%s</strong></div>'
            % (inner, hint))

def vscroll(tiles, hint='&#8597; scroll for more steps &#8597;'):
    inner = ''.join('<div style="margin-bottom:12px;">%s</div>' % t for t in tiles)
    return ('<div style="max-height:560px;overflow-y:auto;padding-right:8px;-webkit-overflow-scrolling:touch;">%s</div>'
            '<div style="text-align:center;font-size:8pt;color:rgba(201,82,1,0.65);letter-spacing:0.22em;'
            'text-transform:uppercase;margin-top:14px;font-family:Arial,sans-serif;"><strong>%s</strong></div>'
            % (inner, hint))

def fname(text):
    return ('<div style="font-size:14pt;color:#eda268;margin-bottom:14px;font-family:Arial,sans-serif;">'
            '<strong>%s</strong></div>' % text)

def dlbutton(href, label):
    return ('<a href="%s" download="" style="background:rgba(255,255,255,0.92);color:#4a1e02;text-decoration:none;'
            'padding:7px 16px;display:inline-block;font-size:11pt;white-space:nowrap;border-top:2px solid #c95201;">'
            '<strong>%s &#11015;</strong></a>' % (href, label))

def pendingbutton(label):
    # framework button, link to be added once the teacher supplies the project folder
    return ('<a href="#" style="background:rgba(255,255,255,0.92);color:#4a1e02;text-decoration:none;'
            'padding:7px 16px;display:inline-block;font-size:11pt;white-space:nowrap;border-top:2px solid #c95201;">'
            '<strong>%s</strong></a>' % label)

def banner(eyebrow, title, tagline):
    return ('<div style="background:linear-gradient(135deg,#000000 0%%,#4a1e02 40%%,#c95201 100%%);'
            'padding:20px 28px 22px;margin:-28px -28px 24px -28px;border-bottom:3px solid #c95201;">'
            '<div style="display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;gap:16px;">'
            '<div style="justify-self:start;"><img src="https://www.creativesilva.com/assets/mrc/MRC_Logo.png" alt="Mark Richardson Center" style="width:min(90px,15vw);height:auto;display:block;" /></div>'
            '<div style="justify-self:center;text-align:center;">'
            '<div style="margin-bottom:6px;"><span style="font-size:14pt;color:#eda268;"><strong>%s</strong></span></div>'
            '<div style="color:#ffffff;font-size:24pt;font-weight:700;line-height:1.1;"><strong>%s</strong></div>'
            '<div style="color:rgba(255,255,255,0.82);margin-top:6px;"><span style="font-size:13pt;font-style:italic;"><strong>%s</strong></span></div>'
            '</div>'
            '<div style="justify-self:end;"></div>'
            '</div></div>' % (eyebrow, title, tagline))

def stepnav(links):
    btns = ''.join('<a href="%s" class="silva-step-btn">%s</a>' % (href, lbl) for href, lbl in links)
    return '<div class="silva-step-nav">%s</div><div class="silva-nav-div"></div>' % btns

NAV = '''  <nav class="silva-nav" aria-label="Module navigation">
    <div class="silva-nav-inner">
      <div class="silva-breadcrumb">
        <a href="/curriculum.html">Curriculum Catalog</a>
        <span class="bc-sep">&rsaquo;</span>
        <a href="/curriculum.html#mrc-da1a" class="bc-hide-sm">Digital Arts 1A</a>
        <span class="bc-sep bc-hide-sm">&rsaquo;</span>
        <span class="bc-current">%(crumb)s</span>
      </div>
      <div class="silva-nav-spacer"></div>
      %(stepnav)s
      <button class="silva-copy-btn" onclick="silvaCopyHTML()" aria-label="Copy Canvas HTML to clipboard">&#128203; Copy Canvas HTML</button>
      <button class="silva-download-btn" onclick="silvaDownloadHTML()" aria-label="Download Canvas HTML as file">&#128229; Download HTML</button>
    </div>
  </nav>'''

SCRIPTS = '''  <script>
    function silvaCopyHTML() {
      const el = document.getElementById('top'); const html = el.outerHTML;
      navigator.clipboard.writeText(html).then(function() {
        var btn = document.querySelector('.silva-copy-btn');
        btn.textContent = '\\u2713 Copied to clipboard!'; btn.classList.add('copied');
        setTimeout(function() { btn.innerHTML = '&#128203; Copy Canvas HTML'; btn.classList.remove('copied'); }, 2500);
      }).catch(function() { alert('Copy failed. Try selecting the page source manually.'); });
    }
    function silvaDownloadHTML() {
      var el = document.getElementById('top'); var html = el.outerHTML;
      var blob = new Blob([html], { type: 'text/html' }); var url = URL.createObjectURL(blob);
      var a = document.createElement('a'); a.href = url; a.download = '%(dl)s';
      document.body.appendChild(a); a.click(); document.body.removeChild(a); URL.revokeObjectURL(url);
    }
  </script>
  <script src="/js/silva-nav.js"></script>'''

def page(filename, title_tag, crumb, links, dl, eyebrow, btitle, tagline, cards):
    body = ''.join(cards)
    html = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n'
            '  <meta charset="UTF-8" />\n'
            '  <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n'
            '  <title>%s</title>\n' % title_tag +
            '  <link rel="icon" type="image/svg+xml" href="/logos/CS_Logo_Only.svg" />\n'
            '  <link rel="apple-touch-icon" href="/logos/CS_Logo_Only.svg" />\n'
            '  <style>:root { --course-accent: #c95201; }</style>\n'
            '  <link rel="stylesheet" href="/css/silva-module.css" />\n'
            '</head>\n<body>\n' +
            (NAV % {'crumb': crumb, 'stepnav': stepnav(links)}) + '\n'
            '  <div class="silva-page">\n  <div id="silva-module-content">\n'
            '  <div id="top" style="width:100%;margin:0 auto;font-family:Arial,sans-serif;color:#ffffff;'
            'background-color:#080808;background-image:linear-gradient(180deg,rgba(8,8,8,0.97) 0%,'
            'rgba(40,20,2,0.94) 50%,rgba(8,8,8,0.97) 100%);background-position:center center;'
            'background-repeat:no-repeat;background-attachment:fixed;overflow:hidden;">\n\n'
            '    <div style="padding:28px 28px 40px;">\n      ' +
            banner(eyebrow, btitle, tagline) + body +
            '\n    </div>\n\n  </div>\n  </div>\n  </div>\n' +
            (SCRIPTS % {'dl': dl}) + '\n</body>\n</html>\n')
    ban_check(html, filename)   # fail loudly rather than ship a banned word
    open(os.path.join(OUT, filename), 'w').write(html)
    print('  %s  divs=%s  em=%d' % (filename, 'OK' if html.count('<div') == html.count('</div>') else 'IMBALANCE',
                                    html.count('—') + html.count('&mdash;')))

# =========================================================================
# PAGE 1: OVERVIEW
# =========================================================================
concepts = [
    tile('Idea 01', 'The Herd', 'After dark, the cattle in the MRC pens stop acting like cattle. They stand in perfect rows, all facing the same way, watching the barn door. The night-feed student is not alone.<br /><strong>Tagline:</strong> &ldquo;The herd is watching.&rdquo;'),
    tile('Idea 02', 'The Pen', 'Something is wrong in the hog barn. The pigs go quiet, then they do not. Whatever has gotten into them has learned how to open the gate.<br /><strong>Tagline:</strong> &ldquo;The pen never goes quiet anymore.&rdquo;'),
    tile('Idea 03', 'Night Shift', 'A student locks up the ag-mechanics shop alone after dark. The machines power on by themselves, and a shadow moves in the sparks.<br /><strong>Tagline:</strong> &ldquo;Some machines never clock out.&rdquo;'),
]
vocab = [
    tile('Term 01', 'Title Treatment', 'The styled design of the movie&rsquo;s name. The font and look set the mood before you read a word.'),
    tile('Term 02', 'Tagline', 'One short, haunting line that hooks you, like &ldquo;You can&rsquo;t find your way out.&rdquo;'),
    tile('Term 03', 'Key Art', 'The main image of the poster, also called the hero image. It carries the whole feeling of the movie.'),
    tile('Term 04', 'Billing Block', 'The thin block of credits at the bottom: the cast, the director, and the studio.'),
    tile('Term 05', 'Mood and Tone', 'The feeling the poster gives, set with color, light, and shadow. Scary posters are dark and moody.'),
    tile('Term 06', 'Teaser vs Theatrical', 'A teaser poster shows just enough to spark curiosity. A theatrical poster shows more right before release.'),
]
required = [
    tile('Must-Have 01', 'A Clear Protagonist', 'Show the star, the hero we follow. We should know who to root for at a glance.'),
    tile('Must-Have 02', 'A Clear Antagonist', 'Show the villain or scary monster. The threat should be obvious and recognizable right away.'),
    tile('Must-Have 03', 'Title', 'The movie name, big and styled to match the scary mood.'),
    tile('Must-Have 04', 'Tagline', 'One short, creepy line that hooks the viewer.'),
    tile('Must-Have 05', 'Subtitle', 'A short second line that adds detail or sets up the story.'),
    tile('Must-Have 06', 'Production Logo', 'A production company or studio logo. Make one up for your film.'),
    tile('Must-Have 07', 'Actor Names', 'At least two or three actor names (your cast), placed with the credits.'),
    tile('Must-Have 08', 'Mood and Hierarchy', 'A dark, moody color grade, and clear type hierarchy so the eye knows what matters most.'),
]
mission = [
    tile('STEP 01', 'Plan', 'Pick a concept, research the genre, cast your hero and villain, and sketch your poster.'),
    tile('STEP 02', 'Capture', 'Capture your moody hero image and supporting photos, then turn in a RAW folder screen capture.'),
    tile('STEP 03', 'Design', 'Build the poster with a title treatment, a tagline, and a billing block.'),
    tile('STEP 04', 'Reflect', 'Answer four questions about your poster and the choices you made.'),
]
page(
    'movieposter-overview.html',
    'Overview | Movie Poster | Digital Arts 1A | Mark Richardson Center',
    'Overview', [('movieposter-step01-plan.html', 'Step 1 &#8594;')],
    'mrc-movieposter-overview-canvas.html',
    'Digital Arts 1A &nbsp;&bull;&nbsp; Module', 'Movie Poster',
    'Sell the scare in one image.',
    [
        headerimg(IMG + 'movieposter-header.png', 'A nighttime movie poster session at the MRC: a student photographer captures an actor holding a flashlight in a foggy field'),
        card('WHAT IS A MOVIE POSTER / 01 / 08', 'One Image, One Scare',
             para('A movie poster is one image that makes you want to see the film. It uses <strong>one strong photo</strong>, a <strong>title</strong>, and a short <strong>tagline</strong> to sell the whole story in a single glance.')
             + para('A scary movie poster does it with <strong>mood</strong>: dark shadows, cold color, and a feeling that something is wrong.')
             + para('For this project you will design a real-looking <strong>movie poster</strong> for a PG-13 scary movie set at the Mark Richardson Center.')),
        card('MOVIE IDEAS / 02 / 08', 'Three Ideas to Get You Started',
             para('Need a starting point? Here are three scary movie <strong>ideas</strong> set right here at the MRC. Use one as it is, or let it spark something of your own.')
             + scrollrow(concepts)
             + para('<strong>Have a better idea? Pitch it.</strong> If you have your own creative concept, run it by <strong>Mr. Silva for approval</strong> first. As long as it stays PG-13 and school-appropriate, original ideas are encouraged.')
             + notecard('DO THIS FIRST', 'Start With Movies You Love', 'Pull up the posters from your <strong>favorite scary movies</strong>. Look at what they do to make you feel scared. You will dig into this more in Step 1, but let those posters spark your own ideas now.')),
        card('KEEP IT PG-13 / 03 / 08', 'Scary, Not Gross',
             para('Scary is great. <strong>Gross is not.</strong> Your movie must stay <strong>PG-13</strong> and school-appropriate. Build fear with <strong>mood, shadow, and suspense</strong>, not blood, gore, or weapons.')
             + para('Think about the scariest part of a movie, the part before anything even happens: the dark hallway, the sound behind you, the thing you cannot quite see. That is your goal.')
             + notecard('THE RULE', 'Get It Approved', 'Mr. Silva must approve your concept before you capture. No blood, no gore, no weapons, nothing that breaks school rules. When in doubt, ask.')),
        card('WHAT YOUR POSTER MUST HAVE / 04 / 08', 'Set the Standard',
             para('Every finished poster must include all eight of these. This is the standard you are graded on. The protagonist and antagonist should be clear and recognizable at first glance.')
             + scrollrow(required)),
        card('WORK AS A TEAM / 05 / 08', 'Brainstorm Together, Build Your Own',
             para('You may work in a <strong>group</strong>. Slow down and brainstorm together: share concept ideas, act in each other&rsquo;s sessions, and trade photos so everyone has plenty to work with.')
             + para('But every student turns in their <strong>own unique poster</strong>. Same group and same session, different design. Your title, your mood, and your choices must be your own.')
             + notecard('TEAM RULE', 'Share Ideas, Not Posters', 'Help each other with ideas, acting, and photos. Then make a poster that is one hundred percent yours.')),
        card('LEARN THE LIGHTING / 06 / 08', 'Watch This Before We Capture',
             videothumb('https://www.youtube.com/watch?v=fPJC1e_MmS0', IMG + 'movieposter-lighting-thumb.png', 'Watch the lighting tutorial on YouTube')
             + para('Most scary posters turn <strong>day into night</strong>, and the secret is <strong>lighting</strong>. We have a <strong>Godox AD200</strong> portable flash with a light stand and a trigger that connects to your <strong>Canon EOS R50</strong>.')
             + para('Watch this short tutorial to see how the lighting works (click the thumbnail). When we head out to capture, Mr. Silva will coach you, but if you have studied this first it will all make sense fast and we can move quickly together.')),
        card('WORDS TO KNOW / 07 / 08', 'Movie Poster Vocabulary',
             para('Learn these six terms. You will use them all the way through the project.')
             + scrollrow(vocab)),
        card('YOUR MISSION / 08 / 08', 'What You Will Do',
             para('You will work like a real movie marketing artist in four steps: plan, capture, design, and reflect.')
             + scrollrow(mission)
             + '<div style="margin-top:18px;">' + dlbutton(ZIP_URL, 'Download the Project Folder') + '</div>'),
    ],
)

# =========================================================================
# PAGE 2: STEP 01 PLAN
# =========================================================================
research = [
    tile('Look For 01', 'Colors', 'What colors keep coming back? Look across a few posters and find the pattern yourself.'),
    tile('Look For 02', 'Fonts', 'Are the titles sharp, rough, hand-drawn, or clean? How does the lettering make you feel?'),
    tile('Look For 03', 'Layout', 'Where do the title, the faces, and the credits sit? How is the empty space used?'),
    tile('Look For 04', 'Hero and Villain', 'How do they show the good guy and the threat? Notice where each one sits and how big they are.'),
    tile('Look For 05', 'Repeated Tricks', 'What shows up on poster after poster? Those repeats are what works in the genre. Find them.'),
]
decide = [
    tile('Decide 01', 'Protagonist', 'Who is the hero, the star we follow? Cast a friend to play them.'),
    tile('Decide 02', 'Antagonist', 'Who or what is the villain or monster? How will you show the threat?'),
    tile('Decide 03', 'Title', 'Name your movie. Short and creepy works best.'),
    tile('Decide 04', 'Tagline', 'Write one haunting line that hooks the viewer.'),
    tile('Decide 05', 'Subtitle', 'A short second line that adds detail or sets up the story.'),
    tile('Decide 06', 'Studio and Cast', 'Make up a production company name and pick two or three actor names for the credits.'),
    tile('Decide 07', 'Location and Mood', 'Pick your spot and the mood you want it to feel like. What colors fit your story?'),
]
scout = [
    tile('Scout 01', 'Walk the Spot', 'Visit your location ahead of time with just a camera. No tripod and no flash, travel light.'),
    tile('Scout 02', 'Capture References', 'Take quick reference photos of a few spots and angles. These are notes, not your final images.'),
    tile('Scout 03', 'Read the Light', 'Notice where the light falls and how the background looks. Look for the cleanest, strongest angle.'),
    tile('Scout 04', 'Decide on a Computer', 'Back in the lab, study your reference photos on the big screen and pick your best spot and angle.'),
    tile('Scout 05', 'Plan the Setup', 'Decide where you, your subject, and your flash will go before you haul all the gear out.'),
]
page(
    'movieposter-step01-plan.html',
    'Step 1: Plan | Movie Poster | Digital Arts 1A | Mark Richardson Center',
    'Step 1',
    [('movieposter-overview.html', '&#8592; Overview'), ('movieposter-step02-capture.html', 'Step 2 &#8594;')],
    'mrc-movieposter-step01-plan-canvas.html',
    'Movie Poster &nbsp;&bull;&nbsp; Step 1', 'Plan Your Poster',
    'Pick your story and sketch the layout.',
    [
        card('PICK YOUR CONCEPT / 01 / 06', 'Choose or Pitch',
             para('Use one of the three ideas from the overview as a starting point, or pitch your own creative concept to <strong>Mr. Silva for approval</strong>. Then write your <strong>logline</strong>: one sentence that says who the story is about, where it happens, and what is wrong.')
             + notecard('KEEP IT PG-13', 'Get It Approved First', 'Your concept must be school-appropriate and approved by Mr. Silva before you capture. Scary with mood and suspense, never with blood, gore, or weapons.')),
        card('RESEARCH THE GENRE / 02 / 06', 'Study Scary Posters You Love',
             para('Start with the scary movies <strong>you</strong> love. Pull up their posters and really look. Then look up a few more from horror and thriller films you have heard about.')
             + para('Hunt for what <strong>keeps showing up</strong>. Good scary posters repeat the tricks that work, so the same colors, fonts, and ideas come back again and again. Your job is to spot those patterns yourself. Spend real time here, good research leads to good design.')
             + scrollrow(research)
             + notecard('SHARE WHAT YOU FIND', 'Borrow the Best, Make It Yours', 'Talk through what each of you noticed. You will see the same tricks come up a lot. Borrow the ones you like, then make your own choices. Your poster does not have to look like anyone else&rsquo;s.')),
        card('WRITE AND CAST / 03 / 06', 'Build Your Movie',
             para('Now decide the pieces of your movie. These choices give you the people, the words, and the look for your poster. Scroll through each one.')
             + scrollrow(decide)),
        card('SKETCH YOUR LAYOUT / 04 / 06', 'Plan the Poster',
             para('On paper, sketch a quick <strong>thumbnail</strong> of your poster. Use <strong>design hierarchy</strong>: plan where each piece goes and how big it is.')
             + para('Show your <strong>protagonist</strong> as the main focus and your <strong>antagonist</strong> (villain or monster) as a clear threat. Then decide where the <strong>title</strong>, <strong>tagline</strong>, <strong>subtitle</strong>, <strong>production logo</strong>, and <strong>actor names</strong> go. That layout is your call: use what you learned from the real posters in your research.')
             + para('Leave room for the text. Both characters and the title should read at a glance.')
             + notecard('TURN IT IN', 'Photograph Your Sketch', 'When your sketch is done, take a clear <strong>photo of it with your phone</strong>. Turn in that <strong>.jpg</strong> to Step 1 in Canvas for grading. Name it:')
             + fname('FirstName LastInitial - Movie Poster Sketch.jpg'),
             floatimg(IMG + 'movieposter-plan-float.png', 'Ricardo Gomez sketching a movie poster layout in a sketchbook at the MRC studio')),
        card('SCOUT YOUR LOCATION / 05 / 06', 'Scout Before You Capture',
             para('Real photographers <strong>scout</strong> a location before the real session. Scouting means visiting a spot early to study the light, the angles, and the background, so session day runs smoothly.')
             + para('Go out with <strong>just your camera</strong>, no flash or tripod yet, and take reference photos. You are not making finals, you are gathering notes to choose the best spot.')
             + scrollrow(scout)
             + notecard('WHY SCOUT', 'A Scouted Session Is a Fast Session', 'When you already know your spot and your setup, session day is spent making great photos instead of figuring out where to stand. Then you bring out the flash and gear.')),
        card('GET IT CHECKED / 06 / 06', 'Get Approved',
             para('Before you capture, show Mr. Silva your <strong>concept</strong>, your <strong>cast and location</strong>, your <strong>scouting photos</strong>, and your <strong>layout sketch</strong>. This is a required checkpoint.')
             + notecard('CHECKPOINT', 'Approval First, Capture Second', 'Your concept must be approved so it stays PG-13 and school-safe. Get the green light, then bring out the camera and flash for Step 2.')),
    ],
)

# =========================================================================
# PAGE 3: STEP 02 CAPTURE
# =========================================================================
heroshot = [
    tile('Frame 01', 'Capture Vertical', 'Turn the camera tall (portrait). Posters are tall, so your hero photo should be too.'),
    tile('Frame 02', 'Use Dramatic Light', 'Light from one side, from below, or with a flashlight. Hard shadows feel scary.'),
    tile('Frame 03', 'Strong Expression', 'Direct your character: a stare, a look back, fear in the eyes. Mood is everything.'),
    tile('Frame 04', 'Leave Title Room', 'Keep the top or bottom a little open so your title and tagline will fit later.'),
    tile('Frame 05', 'Capture a Lot', 'Try many angles, low and high. Creepy angles make a creepy poster.'),
]
page(
    'movieposter-step02-capture.html',
    'Step 2: Capture | Movie Poster | Digital Arts 1A | Mark Richardson Center',
    'Step 2',
    [('movieposter-step01-plan.html', '&#8592; Step 1'), ('movieposter-step03-design.html', 'Step 3 &#8594;')],
    'mrc-movieposter-step02-capture-canvas.html',
    'Movie Poster &nbsp;&bull;&nbsp; Step 2', 'Capture Your Scene',
    'Capture your moody hero image.',
    [
        card('CAPTURE YOUR SCENE / 01 / 05', 'Capture by Day, Go Dark Later',
             para('Go to the spot you scouted: the field, the barn, or the shop. Build fear with <strong>light, shadow, and angle</strong>, not action.')
             + para('We cannot be on campus at night, so you will capture in the <strong>daytime</strong> and turn it into night later in Photoshop.')
             + notecard('CAPTURE VERTICAL', 'Hold the Camera Tall (Portrait)', 'Your poster is a <strong>tall, vertical</strong> shape, so every photo must be captured in <strong>portrait orientation</strong>. Turn the camera <strong>sideways so the frame is taller than it is wide</strong>. A wide (landscape) photo will not fill the poster and leaves empty gaps. If your photo is wider than it is tall, turn the camera and take it again.')
             + notecard('REQUIRED', 'Light It With the Off-Camera Flash', 'You must light your photo with the <strong>off-camera flash</strong> (the Godox AD200 on a stand, triggered from your Canon R50), not just natural light. The flash lets you shape the look and mood: light from one side, from below, or rim-light your subject from behind. Watch the lighting video in the overview first.')
             + notecard('CAPTURE FOR NIGHT', 'Make the Convert Easy', 'Capture on an overcast day or in open shade so the light is soft and even. Keep some <strong>sky</strong> in your frame so you can replace it, and keep harsh sun off your subject. Soft daytime photos turn into night the cleanest.'),
             floatimg(IMG + 'movieposter-capture-float.png', 'Ricardo Gomez photographing his actor in a doorway in daylight at the MRC')),
        card('CAPTURE YOUR PROTAGONIST / 02 / 05', 'Frame the Hero',
             para('Start with your <strong>protagonist</strong>, the star of the film. This hero photo carries the whole poster. Scroll through each pointer as you capture.')
             + scrollrow(heroshot)),
        card('CAPTURE YOUR ANTAGONIST / 03 / 05', 'Capture the Threat',
             para('Now capture your <strong>antagonist</strong>, the villain or scary monster, so it reads as a clear threat. Keep it PG-13: scary, not gross.')
             + para('Ideas: a second actor in deep <strong>shadow</strong>, a <strong>silhouette</strong> in a doorway, a figure in a mask, a pair of eyes, or a looming shape you will darken later. Often the villain looms large or hides in the dark.')
             + para('Also grab <strong>two or more atmosphere photos</strong>: fog, the empty location, a creepy detail, or a texture, to blend in when you design.')),
        card('ORGANIZE YOUR FILES / 04 / 05', 'Keep It Organized',
             para('Use the <strong>project folder</strong> you downloaded from the overview. If you have not yet, move it into your <strong>OneDrive Digital Arts</strong> folder.')
             + para('Offload all your <strong>RAW</strong> files into the <strong>RAW Images</strong> subfolder inside it. Keep every part of this project organized here.')),
        card('TURN IT IN / 05 / 05', 'Screen Capture Your RAW Folder',
             para('Open <strong>Finder</strong> and switch to <strong>Icon view</strong> so you can see the photo thumbnails.')
             + para('Open your <strong>RAW Images</strong> folder so the window shows the folder name and your thumbnails inside. Press the <strong>F15</strong> key to take the screen capture. On our Macs, F15 saves it straight to your <strong>Desktop</strong> as a PNG.')
             + para('Find it on the Desktop and rename it:')
             + fname('FirstName LastInitial - Movie Poster (PNG)')
             + imgfull(IMG + 'pano-raw-folder-screenshot.png', 'Example screen capture of a RAW Images folder in Finder Icon view', 'Your screen capture should look like this')
             + para('Upload the PNG screen capture to Step 2 in Canvas.')),
    ],
)

# =========================================================================
# PAGE 4: STEP 03 DESIGN
# =========================================================================
words = [
    tile('Words 01', 'Tagline and Subtitle', 'Add your one creepy <strong>tagline</strong> and a short <strong>subtitle</strong>. Keep both short and easy to read. You decide where they go.'),
    tile('Words 02', 'Actor Names', 'Add 2 to 3 <strong>actor names</strong>. Decide which names are biggest and where they belong, the way you saw on the real posters you studied.'),
    tile('Words 03', 'Production Logo', 'Add your made-up <strong>production company</strong> logo or name. You choose how big it is and where it sits.'),
    tile('Words 04', 'Billing and Rating', 'Add a thin <strong>billing block</strong> (cast, director, studio) plus the PG-13 rating and a release line.'),
    tile('Words 05', 'Use Type Hierarchy', 'This is the real challenge: make the most important words biggest and the least important smallest. Size and placement tell the eye what matters. The order is your call.'),
    tile('Words 06', 'Keep It Readable', 'Dark posters can hide text. Add a soft glow or shadow so every word still pops.'),
]
dafont_steps = [
    tile('daFont 01', 'Browse and Download', 'Go to <strong>dafont.com</strong>, find a font you like (try the Horror or Gothic categories), and click <strong>Download</strong>. A .zip saves to your Downloads.'),
    tile('daFont 02', 'Unzip the File', 'In Finder, open <strong>Downloads</strong> and double-click the .zip to unzip it. Inside is a font file that ends in <strong>.ttf</strong> or <strong>.otf</strong>.'),
    tile('daFont 03', 'Install the Font', 'Double-click the font file. <strong>Font Book</strong> opens with a preview. Click <strong>Install Font</strong>. The font is now on the Mac.'),
    tile('daFont 04', 'Use It in Photoshop', 'If Photoshop was open, quit and reopen it so it sees the new font. Pick the <strong>Type tool</strong> and find your font in the font menu.'),
]
adobe_steps = [
    tile('Adobe 01', 'Open Adobe Fonts', 'Go to <strong>fonts.adobe.com</strong> and sign in with your school Adobe account, the same one you use for Photoshop.'),
    tile('Adobe 02', 'Find a Font', 'Browse or search for a font that fits your scary mood. Use the filters for a bold or display style.'),
    tile('Adobe 03', 'Activate It', 'Open the font family and turn on the <strong>Add font</strong> toggle. Adobe installs it for you, with no download.'),
    tile('Adobe 04', 'Use It in Photoshop', 'Back in Photoshop, pick the <strong>Type tool</strong> and find your activated font in the font menu. It shows a small cloud icon.'),
]
page(
    'movieposter-step03-design.html',
    'Step 3: Design | Movie Poster | Digital Arts 1A | Mark Richardson Center',
    'Step 3',
    [('movieposter-step02-capture.html', '&#8592; Step 2'), ('movieposter-step04-reflection.html', 'Step 4 &#8594;')],
    'mrc-movieposter-step03-design-canvas.html',
    'Movie Poster &nbsp;&bull;&nbsp; Step 3', 'Build Your Poster',
    'Design it like the real thing.',
    [
        card('SET UP YOUR POSTER / 01 / 07', 'Open the Template',
             para('Open the <strong>Movie Poster Template</strong> from your project folder with <strong>File &gt; Open</strong>. It is already built for you: <strong>13 by 19 inches</strong>, RGB color, 300 ppi. You do not need to make your own.')
             + para('You will see <strong>cyan guide lines</strong> a half inch in from every edge. These lines <strong>do not print</strong>. They mark the <strong>text-safe area</strong>: keep your <strong>title, actor names, production logo, and anything important</strong> inside the lines so nothing gets trimmed off.')
             + para('Your <strong>background must full bleed</strong>. Extend the background, and your <strong>protagonist</strong>, <strong>past the cyan lines all the way to the edges</strong> of the artboard, with no white gaps. Posters are cut at the edge, so the art has to run right off the page.')
             + notecard('LOCK THEM', 'Lock Your Guides', 'So you do not move the guides by accident, go to <strong>View &gt; Lock Guides</strong>. They will stay put while you work.')
             + para('Bring in your <strong>antagonist</strong> (villain or monster) too, looming or in shadow, so both characters are clear at a glance. Darken the background so it feels moody, and save as a <strong>.PSD</strong> in your project folder.'),
             floatimg(IMG + 'movieposter-template-guides.png', 'The 13 by 19 inch movie poster template in Photoshop, showing the cyan text-safe guide lines a half inch in from each edge')),
        card('SET THE MOOD / 02 / 07', 'Turn Day into Night',
             videothumb('https://www.youtube.com/watch?v=WmbYzkcjQ7E', IMG + 'movieposter-daynight-thumb.png', 'Turning day into night in Photoshop with LUT profiles, one-minute tutorial')
             + para('Set the mood early. It is one of the first edits and it shapes every choice after it. You captured in the daytime, so make it <strong>night</strong> and grade the whole poster dark, cold, and tense.')
             + para('Swap the bright sky first: <strong>Edit &gt; Sky Replacement</strong>, and pick a dark, stormy, or night sky. Then grade with the <strong>Camera Raw Filter</strong> (<strong>Filter &gt; Camera Raw Filter</strong>): lower the brightness, cool the colors toward blue, deepen the shadows, and add a <strong>vignette</strong>.')
             + para('For a fast color grade, watch the <strong>one-minute tutorial</strong> on turning <strong>day into night with LUT profiles</strong> (Edit &gt; Color Lookup). Then blend in your <strong>supporting images</strong> for fog or texture until it feels like a real horror one-sheet.')),
        card('MATCH THE MOOD / 03 / 07', 'Make Every Choice Match',
             para('Now that your mood is set, <strong>match every choice to it</strong>. A poster feels right when the color, the font, and the lighting all tell the same story.')
             + para('Pick a <strong>font</strong> that feels scary: rough, sharp, or hand-drawn. Use <strong>colors</strong> that fit the dread, like black, cold blue, or deep red. Keep your <strong>lighting</strong> dark and your shadows heavy. If any piece does not feel scary, change it.'),
             floatimg(IMG + 'movieposter-design-float.png', 'Ricardo Gomez designing a dark, moody movie poster in Photoshop at an iMac in the MRC lab')),
        card('GET YOUR FONTS / 04 / 07', 'Find and Install a Font',
             para('Your title needs the right font. You have two places to get one: '
                  '<a href="https://www.dafont.com" style="color:#eda268;text-decoration:underline;"><strong>dafont.com</strong></a> (free downloads) and '
                  '<a href="https://fonts.adobe.com" style="color:#eda268;text-decoration:underline;"><strong>Adobe Fonts</strong></a> (built into your Adobe account). Here is how to use each.')
             + para('<strong>Option A: dafont.com</strong>, download and install:')
             + scrollrow(dafont_steps)
             + para('<strong>Option B: Adobe Fonts</strong>, activate with no download:')
             + scrollrow(adobe_steps)),
        card('DESIGN THE TITLE TREATMENT / 05 / 07', 'Make the Title',
             para('Your movie title is the star. Using the font you just installed, make it big and bold. <strong>You decide where it lives</strong> on the poster, use what you learned from the real posters you studied.')
             + para('Add a soft glow, a rough edge, or a shadow so the title stands out against the dark image.')),
        card('ADD YOUR WORDS / 06 / 07', 'Tagline, Credits, and Rating',
             para('Use the <strong>Type tool</strong> to add the rest of the words. Scroll through each pointer.')
             + scrollrow(words)),
        card('SAVE AND SUBMIT / 07 / 07', 'Save as JPG and Submit',
             para('When your poster is done, flatten it with <strong>Layer &gt; Flatten Image</strong>. Keep a PSD only if you want one.')
             + para('Turn in a <strong>JPG</strong>, not a PSD. Use <strong>File &gt; Save a Copy</strong>, choose <strong>JPG</strong>, full size. Name it:')
             + fname('FirstName LastInitial - Movie Poster.jpg')
             + para('Submit your finished poster JPG to Step 3 in Canvas.')),
    ],
)

# =========================================================================
# PAGE 5: STEP 04 REFLECTION
# =========================================================================
questions = [
    tile('Question 01', 'Your Concept', 'Which concept did you choose or pitch, and what makes it scary?'),
    tile('Question 02', 'Working Together', 'This was your first project with a partner. How did teaming up on the concept help you, and what was tricky about working together?'),
    tile('Question 03', 'Off-Camera Light', 'This was your first time using an off-camera flash to light a photo. How did the flash change your photo, and what did you learn about lighting?'),
    tile('Question 04', 'Day to Night', 'How did you turn your daytime photo into a scary night scene? What did you change in Photoshop?'),
    tile('Question 05', 'The Trailer', 'If your movie were real, what would the trailer show? Would you watch it?'),
]
page(
    'movieposter-step04-reflection.html',
    'Step 4: Reflection | Movie Poster | Digital Arts 1A | Mark Richardson Center',
    'Step 4',
    [('movieposter-step03-design.html', '&#8592; Step 3')],
    'mrc-movieposter-step04-reflection-canvas.html',
    'Movie Poster &nbsp;&bull;&nbsp; Step 4', 'Reflection',
    'Look back at your poster.',
    [
        card('ANSWER FIVE QUESTIONS / 01 / 02', 'Reflect on Your Work',
             para('A reflection helps you learn from your work. Open the <strong>reflection document</strong> in your project folder and answer all five questions in complete sentences.')
             + scrollrow(questions)),
        card('TURN IT IN / 02 / 02', 'Submit Your Reflection',
             para('The reflection document is inside your <strong>project folder</strong>. Type your answers, save the document, and name it:')
             + fname('FirstName LastInitial - Movie Poster Reflection.docx')
             + para('Upload your finished reflection to Step 4 in Canvas to complete the project.'),
             floatimg(IMG + 'movieposter-reflection-float.png', 'Ricardo Gomez holding a printed proof of his finished movie poster at the MRC lab')),
    ],
)

print('done')
