#!/usr/bin/env python3
"""Finals snack sign-up: 3 Canvas announcements (Photo 1, Photo 2, Digital Arts), Canvas-safe angular style.

Reuse each finals: edit FINALS (dates/times from PV Tools schedule-data.js) and HERO, then run:
    python3 tools/build-finals-snack-announcements.py
Writes curriculum/shared/finals-snack-announcements.html: one helper page with a Copy button per course.
"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
try:
    from silva_framework import ban_check, banner, top_wrap
except Exception:
    raise

SITE = 'https://www.creativesilva.com'
SIGNUP = SITE + '/finals-snacks.html'
HERO = SITE + '/assets/images/finals/finals-snacks-hero-v3.jpg'
LOGO = SITE + '/assets/PV_Square_Logo.png'
QR = SITE + '/assets/images/finals/finals-snacks-qr-v1.png'

FINALS = {  # period: (EN day, ES day, time)
    '1': ('Wednesday, Dec. 16', 'mi&eacute;rcoles 16 de diciembre', '8:30 to 10:20 AM'),
    '2': ('Wednesday, Dec. 16', 'mi&eacute;rcoles 16 de diciembre', '10:40 AM to 12:30 PM'),
    '7': ('Wednesday, Dec. 16', 'mi&eacute;rcoles 16 de diciembre', '1:10 to 3:00 PM'),
    '4': ('Thursday, Dec. 17', 'jueves 17 de diciembre', '11:05 AM to 1:00 PM'),
    '5': ('Friday, Dec. 18', 'viernes 18 de diciembre', '8:30 to 10:25 AM'),
    '6': ('Friday, Dec. 18', 'viernes 18 de diciembre', '11:05 AM to 1:00 PM'),
}
COURSES = [  # (key, EN name, ES name, periods in finals order)
    ('photo1', 'Photography 1-A', 'Fotograf&iacute;a 1-A', ['1', '7', '5', '6']),
    ('photo2', 'Photography 2-A', 'Fotograf&iacute;a 2-A', ['4']),
    ('da1', 'Digital Arts 1-A', 'Artes Digitales 1-A', ['2']),
]

TEAL, TEAL_L, GOLD, GOLD_L, ORANGE = '#00b8b8', '#80e0e0', '#f5b301', '#ffd166', '#FF6B1A'
CARD = ('background:linear-gradient(180deg,rgba(0,116,116,0.10) 0%,rgba(0,116,116,0.03) 100%);'
        'border:1px solid rgba(0,184,184,0.35);padding:26px 28px;margin-bottom:20px;')
P = 'font-family:Arial,sans-serif;font-size:13pt;line-height:1.55;color:#e8f4f4;margin:0 0 12px;'


def header(title, accent, light):
    return ('<div style="display:flex;align-items:center;gap:12px;background:linear-gradient(90deg,rgba(0,0,0,0.45) 0%,'
            f'rgba(0,0,0,0.28) 45%,rgba(0,0,0,0) 100%);border-left:5px solid {accent};padding:12px 18px;margin-bottom:12px;">'
            f'<span style="font-family:Arial,sans-serif;font-size:17pt;color:{light};line-height:1.15;"><strong>{title}</strong></span></div>'
            f'<div style="height:2px;background:{accent};width:60px;margin-bottom:18px;"></div>')


def button(label, sub):
    return ('<div style="background:linear-gradient(135deg,#00b8b8 0%,rgba(0,184,184,0.08) 100%);padding:2px;margin:18px 0 6px;">'
            f'<a href="{SIGNUP}" target="_blank" rel="noopener" style="display:block;text-decoration:none;color:#ffffff;'
            'background:linear-gradient(135deg,#094043 0,#094043 28px,#041d1c 28px,#041d1c 100%);padding:18px 16px;text-align:center;">'
            f'<span style="font-family:Arial,sans-serif;font-size:15pt;letter-spacing:0.06em;text-transform:uppercase;"><strong>{label}</strong></span><br />'
            f'<span style="font-family:Arial,sans-serif;font-size:10pt;color:#5eead4;">{sub}</span></a></div>')


def qr_row(es):
    txt = ('Escanea el c&oacute;digo con tu iPad, o toca el bot&oacute;n de arriba.' if es
           else 'Scan this code with your iPad, or tap the button above.')
    return ('<table role="presentation" style="width:100%;border-collapse:collapse;margin-top:12px;"><tr>'
            f'<td style="width:130px;padding:0 16px 0 0;vertical-align:middle;"><img src="{QR}" alt="QR code for the snack sign-up page" '
            'style="display:block;width:120px;height:120px;background:#ffffff;padding:4px;" /></td>'
            f'<td style="vertical-align:middle;"><p style="{P}margin:0;"><strong>{txt}</strong></p>'
            f'<p style="font-family:Arial,sans-serif;font-size:11pt;color:#80e0e0;margin:6px 0 0;">creativesilva.com/finals-snacks.html</p></td></tr></table>')


def big_button(label, sub):
    """One giant tap target (Chris 2026-12-15: students were confused; just a great big sign-up button)."""
    return ('<div style="margin:20px 0 6px;">'
            f'<a href="{SIGNUP}" target="_blank" rel="noopener" style="display:block;text-decoration:none;'
            'background:#00b8b8;color:#04201f;padding:30px 16px;text-align:center;border:3px solid #a9f2f2;">'
            f'<span style="font-family:Arial,sans-serif;font-size:28pt;line-height:1.1;letter-spacing:0.04em;text-transform:uppercase;"><strong>{label}</strong></span><br />'
            f'<span style="font-family:Arial,sans-serif;font-size:12pt;color:#04201f;">{sub}</span></a></div>')


def embed(es):
    """The live sign-up form itself, inside the announcement (Chris 2026-12-15: students must see the
    student ID box right in Canvas). Canvas keeps iframes; the button below is the fallback."""
    lang = 'es' if es else 'en'
    title = 'Lista de botanas' if es else 'Snack sign-up'
    return ('<div style="border:1px solid rgba(0,184,184,0.45);margin:14px 0 10px;background:#06121a;">'
            f'<iframe src="{SIGNUP}?embed=1&amp;lang={lang}" title="{title}" '
            'style="width:100%;height:660px;border:0;display:block;"></iframe></div>')


def sched_rows(periods, es):
    rows = []
    for p in periods:
        en_day, es_day, t = FINALS[p]
        per = ('Periodo ' if es else 'Period ') + p
        day = es_day if es else en_day
        if es:
            t = t.replace(' to ', ' a ')
        rows.append('<tr><td style="padding:10px 14px;border-bottom:1px solid rgba(0,184,184,0.2);font-family:Arial,sans-serif;'
                    f'font-size:13pt;color:{TEAL_L};white-space:nowrap;"><strong>{per}</strong></td>'
                    '<td style="padding:10px 14px;border-bottom:1px solid rgba(0,184,184,0.2);font-family:Arial,sans-serif;'
                    f'font-size:13pt;color:#e8f4f4;">{day} &middot; {t}</td></tr>')
    return ('<table role="presentation" style="width:100%;border-collapse:collapse;background:rgba(0,0,0,0.25);">'
            + ''.join(rows) + '</table>')


def section(course_name, periods, es):
    """Simple order (Chris 2026-12-15): banner with the language toggle, short verbiage + sign-up,
    then the header image centered, right above the finals schedule, then one line of rules."""
    if not es:
        head = banner(f'Mr. Silva &middot; {course_name}', 'Finals Week Snacks', 'Sign up today', '#espanol', '')
        intro = 'You may bring a snack to share on finals day. Tap the big button to sign up.'
        btn = big_button('Snack Sign-Up', 'Tap here')
        sched_t, rule = f'Your Final &middot; {course_name}', ('Snacks on finals day only. Keep food away from the computers. '
                                                               'Clean up before you leave.')
    else:
        head = banner(f'Mr. Silva &middot; {course_name}', 'Botanas para el Final', 'Inscr&iacute;bete hoy', '#top', '')
        intro = 'Puedes traer una botana para compartir el d&iacute;a del final. Toca el bot&oacute;n grande para inscribirte.'
        btn = big_button('Inscr&iacute;bete Aqu&iacute;', 'Toca aqu&iacute;')
        sched_t, rule = f'Tu Final &middot; {course_name}', ('Botanas solo el d&iacute;a del final. Mant&eacute;n la comida lejos '
                                                             'de las computadoras. Limpia tu lugar antes de salir.')
    return (head
            + f'<div style="{CARD}"><p style="{P}">{intro}</p>{btn}</div>'
            + f'<img src="{HERO}" alt="Two students share snacks at a table in the lab" '
              'style="display:block;width:92%;height:auto;margin:0 auto 20px;" />'
            + f'<div style="{CARD}">' + header(sched_t, TEAL, TEAL_L) + sched_rows(periods, es) + '</div>'
            + f'<div style="background:rgba(245,179,1,0.12);border:1px solid rgba(245,179,1,0.35);border-left:5px solid {GOLD};'
              f'padding:14px 18px;margin-bottom:8px;"><p style="{P}margin:0;">{rule}</p></div>')


def announcement(key, en, es_name, periods):
    return top_wrap(section(en, periods, False), section(es_name, periods, True))


def page(blocks):
    tabs = ''.join(
        f'<section style="margin:0 0 40px;"><div style="display:flex;align-items:center;gap:12px;margin:0 0 12px;">'
        f'<h2 style="margin:0;font:700 18px Arial,sans-serif;color:#80e0e0;">{en} &middot; Periods {", ".join(per)}</h2>'
        f'<button onclick="copyAnn(\'{key}\',this)" style="margin-left:auto;height:42px;padding:0 20px;border:0;background:#007474;color:#fff;'
        f'font:700 13px Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;cursor:pointer;">Copy Canvas HTML</button></div>'
        f'<div id="ann-{key}">{html_}</div></section>'
        for key, en, per, html_ in blocks)
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>Finals Snack Announcements | Mr. Silva</title><meta name="robots" content="noindex">'
            '<link rel="stylesheet" href="/css/silva-module.css"></head>'
            '<body style="background:#0b0f12;margin:0;"><div style="max-width:1100px;margin:0 auto;padding:24px 16px;">'
            '<p style="font:14px Arial,sans-serif;color:#9fb7c2;margin:0 0 24px;">Teacher helper: tap Copy Canvas HTML, then in Canvas open '
            'Announcements, click Add Announcement, open the HTML Editor, and paste.</p>'
            + tabs +
            '</div><script>function copyAnn(k,b){var h=document.getElementById("ann-"+k).innerHTML;'
            'navigator.clipboard.writeText(h).then(function(){var t=b.textContent;b.textContent="Copied";setTimeout(function(){b.textContent=t;},1500);});}'
            '</script><script src="/js/silva-nav.js"></script></body></html>')


def main():
    blocks = [(k, en, per, announcement(k, en, es, per)) for k, en, es, per in COURSES]
    out = page(blocks)
    assert '—' not in out and '&mdash;' not in out
    if ban_check:
        ban_check(out, 'finals-snack-announcements')
    path = os.path.join(os.path.dirname(__file__), '..', 'curriculum', 'shared', 'finals-snack-announcements.html')
    with open(path, 'w') as f:
        f.write(out)
    print('wrote', os.path.normpath(path))


if __name__ == '__main__':
    main()
