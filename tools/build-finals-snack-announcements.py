#!/usr/bin/env python3
"""Finals snack sign-up: 3 Canvas announcements (Photo 1, Photo 2, Digital Arts), Canvas-safe angular style.

Reuse each finals: edit FINALS (dates/times from PV Tools schedule-data.js) and HERO, then run:
    python3 tools/build-finals-snack-announcements.py
Writes curriculum/shared/finals-snack-announcements.html: one helper page with a Copy button per course.
"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
try:
    from silva_framework import ban_check
except Exception:
    ban_check = None

SITE = 'https://www.creativesilva.com'
SIGNUP = SITE + '/finals-snacks.html'
HERO = SITE + '/assets/images/finals/finals-snacks-hero-v2.jpg'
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
    if not es:
        intro = ('Finals day is a long class, so this time snacks are welcome. Bring something to share with '
                 'the class, like chips, cookies, or juice pouches.')
        how = ('Tap the button below, or scan the code with your iPad. Type your student ID, then type the snack you will bring. Your name and '
               'snack show up on the class list right away. Want to change it? Go back to the same page and sign in again.')
        rules = ['Snacks are allowed in the lab on finals day only.', 'Keep food and drinks away from the computers.',
                 'Clean up your space before you leave.']
        return (f'<div style="{CARD}">' + header('Finals Snack Sign-Up', TEAL, TEAL_L)
                + f'<p style="{P}">{intro}</p><p style="{P}">{how}</p>'
                + button('Sign Up for a Snack', 'Inscr&iacute;bete para traer una botana') + qr_row(False) + '</div>'
                + f'<div style="{CARD}">' + header(f'Your Final &middot; {course_name}', TEAL, TEAL_L)
                + sched_rows(periods, False)
                + f'<p style="{P}margin-top:14px;">Find your period. That is your final time.</p></div>'
                + f'<div style="{CARD}border-left:5px solid {GOLD};">' + header('Snack Rules', GOLD, GOLD_L)
                + ''.join(f'<p style="{P}"><span style="color:{GOLD};">&#9632;</span>&nbsp; {r}</p>' for r in rules)
                + '</div>')
    intro = ('El d&iacute;a del final es una clase larga, as&iacute; que esta vez puedes traer botanas. Trae algo para '
             'compartir con la clase, como papitas, galletas o jugos.')
    how = ('Toca el bot&oacute;n de abajo, o escanea el c&oacute;digo con tu iPad. Escribe tu n&uacute;mero de estudiante y luego la botana que vas a traer. '
           'Tu nombre y tu botana aparecen en la lista de la clase de inmediato. &iquest;Quieres cambiarla? Regresa a la '
           'misma p&aacute;gina e inicia sesi&oacute;n otra vez.')
    rules = ['Puedes comer en el laboratorio solo el d&iacute;a del final.', 'Mant&eacute;n la comida y las bebidas lejos de las computadoras.',
             'Limpia tu lugar antes de salir.']
    return (f'<div style="{CARD}">' + header('Lista de Botanas para el Final', TEAL, TEAL_L)
            + f'<p style="{P}">{intro}</p><p style="{P}">{how}</p>'
            + button('Inscr&iacute;bete', 'Sign up for a snack') + qr_row(True) + '</div>'
            + f'<div style="{CARD}">' + header(f'Tu Final &middot; {course_name}', TEAL, TEAL_L)
            + sched_rows(periods, True)
            + f'<p style="{P}margin-top:14px;">Busca tu periodo. Esa es la hora de tu final.</p></div>'
            + f'<div style="{CARD}border-left:5px solid {GOLD};">' + header('Reglas de las Botanas', GOLD, GOLD_L)
            + ''.join(f'<p style="{P}"><span style="color:{GOLD};">&#9632;</span>&nbsp; {r}</p>' for r in rules)
            + '</div>')


def announcement(key, en, es_name, periods):
    return ('<div style="background:#080808;background-image:linear-gradient(180deg,rgba(0,116,116,0.22) 0%,rgba(8,8,8,0) 420px);'
            'padding:22px;color:#e8f4f4;">'
            f'<img src="{HERO}" alt="Two students share snacks at a table in the photo lab" style="display:block;width:100%;height:auto;margin:0 0 20px;" />'
            '<div style="display:flex;align-items:center;gap:14px;margin:0 0 20px;">'
            f'<img src="{LOGO}" alt="Pioneer Valley" style="width:52px;height:52px;display:block;" />'
            f'<div><div style="font-family:Arial,sans-serif;font-size:10pt;letter-spacing:0.18em;text-transform:uppercase;color:{TEAL_L};">'
            f'Mr. Silva &middot; {en}</div><div style="font-family:Arial,sans-serif;font-size:22pt;color:#ffffff;line-height:1.15;">'
            '<strong>Finals Week Snacks</strong></div></div></div>'
            + section(en, periods, False)
            + '<div id="espanol" style="height:2px;background:linear-gradient(90deg,#00b8b8,rgba(0,184,184,0));margin:10px 0 26px;"></div>'
            + f'<div style="font-family:Arial,sans-serif;font-size:10pt;letter-spacing:0.18em;text-transform:uppercase;color:{TEAL_L};margin-bottom:14px;">Espa&ntilde;ol &middot; {es_name}</div>'
            + section(es_name, periods, True)
            + '</div>')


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
