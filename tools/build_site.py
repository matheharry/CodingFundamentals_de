#!/usr/bin/env python3
"""Build the static website in docs/ (GitHub Pages) from the German lessons.

    python tools/build_site.py

The pages show every German tutorial text of the repository and link the world
download.  Run it again after a text change.
"""
import html
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
OWNER = 'matheharry'
REPO = 'CodingFundamentals_de'
PAGES_URL = 'https://%s.github.io/%s/' % (OWNER, REPO)
SITE_NAME = 'Coding Fundamentals – Deutsch'

LESSONS = [
    ('1-1_de', 'Block 1 · Lektion 1', 'Bewegung und der Agent',
     'Block 1 Lesson 1 (Deutsch).mcworld', 'lektion-1-1.html',
     ['welcome', 'agent-move', 'agent-up', 'last-room']),
    ('1-2_de', 'Block 1 · Lektion 2', 'Hilfe für die Meeresschildkröten',
     'Block 1 Lesson 2 (Deutsch).mcworld', 'lektion-1-2.html',
     ['tracks', 'blocked-path', 'garbage']),
    ('1-3_de', 'Block 1 · Lektion 3', 'Schleifen und Bedingungen',
     'Block 1 Lesson 3 (Deutsch).mcworld', 'lektion-1-3.html',
     ['locate-cub', 'chasm', 'higher-ground', 'separated-family']),
    ('1-4_de', 'Block 1 · Lektion 4', 'Bambus und Verstecke',
     'Block 1 Lesson 4 (Deutsch).mcworld', 'lektion-1-4.html',
     ['secure_area', 'bamboo_border', 'hideaway', 'flower']),
    ('1-5_de', 'Block 1 · Lektion 5', 'Tiere und Gehege',
     'Block 1 Lesson 5 (Deutsch).mcworld', 'lektion-1-5.html',
     ['chicken_coup', 'cattle', 'hazing', 'clear_area']),
    ('1-6_de', 'Block 1 · Lektion 6', 'Gemeinsame Aufgabe',
     'Block 1 Lesson 6 (Deutsch).mcworld', 'lektion-1-6.html',
     ['animal']),
    ('2-1_de', 'Block 2 · Lektion 1', 'Erkennen und Bauen',
     'Block 2 Lesson 1 (Deutsch).mcworld', 'lektion-2-1.html',
     ['material_detect', 'surrounding_detect', 'spiral', '3d_space',
      'simulations']),
    ('2-2_de', 'Block 2 · Lektion 2', 'Sammeln im Weltraum',
     'Block 2 Lesson 2 (Deutsch).mcworld', 'lektion-2-2.html',
     ['find_crater', 'locate_sample', 'find_surface', 'help_agent',
      'gathering']),
    ('2-3_de', 'Block 2 · Lektion 3', 'Fehlersuche auf Mond und Mars',
     'Block 2 Lesson 3 (Deutsch).mcworld', 'lektion-2-3.html',
     ['activity_1', 'activity_2', 'activity_3', 'activity_4',
      'activity_5']),
    ('2-4_de', 'Block 2 · Lektion 4', 'Von Ganymed bis Saturn',
     'Block 2 Lesson 4 (Deutsch).mcworld', 'lektion-2-4.html',
     ['activity_1', 'activity_2', 'activity_3', 'activity_4',
      'activity_5']),
    ('2-5_de', 'Block 2 · Lektion 5', 'Uranus und Neptun',
     'Block 2 Lesson 5 (Deutsch).mcworld', 'lektion-2-5.html',
     ['activity-1']),
    ('2-6_de', 'Block 2 · Lektion 6', 'Freies Bauen im Weltraum',
     'Block 2 Lesson 6 (Deutsch).mcworld', 'lektion-2-6.html',
     ['space']),
    ('3-1_de', 'Block 3 · Lektion 1', 'Zeitreise: Tests vor dem Zeittor',
     'Block 3 Lesson 1 (Deutsch).mcworld', 'lektion-3-1.html',
     ['activity_1', 'activity_2', 'activity_3', 'activity_4', 'activity_5']),
    ('3-2_de', 'Block 3 · Lektion 2', 'Zeitreise in die Urzeit',
     'Block 3 Lesson 2 (Deutsch).mcworld', 'lektion-3-2.html',
     ['activity_1', 'activity_2', 'activity_3']),
    ('3-4_de', 'Block 3 · Lektion 4', 'Wilder Westen: Goldrausch und Rathaus',
     'Block 3 Lesson 4 (Deutsch).mcworld', 'lektion-3-4.html',
     ['activity_1', 'activity_2', 'activity_3']),
    ('3-5_de', 'Block 3 · Lektion 5', 'Dachfarm und Rote Bete',
     'Block 3 Lesson 5 (Deutsch).mcworld', 'lektion-3-5.html',
     ['activity_1', 'activity_2', 'activity_3', 'activity_4']),
    ('3-6_de', 'Block 3 · Lektion 6', 'Freies Bauen: Deine eigene Geschichte',
     'Block 3 Lesson 6 (Deutsch).mcworld', 'lektion-3-6.html',
     ['lesson-18']),
]

BLOCK = re.compile(r'``\|\|([^|]+)\|\|``')
# Fallback titles for tutorials that have no heading of their own.
TITLES = {'welcome': 'Willkommen'}


# ---------------------------------------------------------------- markdown --
def inline(text):
    text = html.escape(text, quote=False)
    text = BLOCK.sub(lambda m: '<code class="block">%s</code>'
                     % m.group(1).split(':')[-1].strip(), text)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)


def render_md(text, skip_first_h1=False):
    out, para = [], []
    dropped_h1 = False

    def flush():
        if para:
            out.append('<p>%s</p>' % ' '.join(para))
            del para[:]

    lines = text.replace('\r\n', '\n').split('\n')
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith('### @'):              # tutorial metadata, not text
            i += 1
        elif s.startswith('```'):
            flush()
            lang = s[3:].strip()
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code.append(lines[i].rstrip())
                i += 1
            i += 1
            caption = {'ghost': 'Lösung – Ghost-Blöcke',
                       'template': 'Vorlage'}.get(lang, 'Code')
            out.append('<figure><figcaption>%s</figcaption>'
                       '<pre><code>%s</code></pre></figure>'
                       % (caption, html.escape('\n'.join(code).strip('\n'))))
        elif s.startswith('#### ~'):
            flush()
            out.append('<h3 class="hint">Tipp</h3>')
            i += 1
        elif s.startswith('## '):
            flush()
            out.append('<h3>%s</h3>' % inline(s[3:]))
            i += 1
        elif s.startswith('# '):
            flush()
            # the first heading is already the title of the card
            if skip_first_h1 and not dropped_h1:
                dropped_h1 = True
            else:
                out.append('<h2>%s</h2>' % inline(s[2:]))
            i += 1
        elif not s:
            flush()
            i += 1
        else:
            para.append(inline(s))
            i += 1
    flush()
    return '\n'.join(out)


def first_heading(text):
    for line in text.split('\n'):
        if line.startswith('# '):
            return line[2:].strip()
    return ''


# ------------------------------------------------------------------- pages --
def layout(title, body, depth=0):
    up = '../' * depth
    return """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<link rel="stylesheet" href="%sstyle.css">
</head>
<body>
<header class="site"><div class="wrap">
<span class="brand">Coding Fundamentals – Deutsch</span>
<nav><a href="%sindex.html">Start</a></nav>
</div></header>
<main>
%s
</main>
<footer class="site">
Deutsche Fassung der Minecraft-Education-Unterrichtsreihe „Coding Fundamentals“.
<a href="https://github.com/%s/%s">Quelltext auf GitHub</a>
</footer>
</body>
</html>
""" % (html.escape(title), up, up, body, OWNER, REPO)


def download_url(path):
    """World files live outside docs/, so the download goes to GitHub."""
    return 'https://github.com/%s/%s/raw/main/%s' % (
        OWNER, REPO, urllib.parse.quote(path))


def tutorial_link(folder, name):
    return ('https://minecraft.makecode.com/?ipc=1&inGame=1&lang=de&noRunOnX=1'
            '#tutorial:github:%s/%s/%s/%s' % (OWNER, REPO, folder, name))


def build():
    os.makedirs(DOCS, exist_ok=True)
    rows, cards = [], []

    for folder, label, topic, world, page, names in LESSONS:
        world_path = '%s/%s' % (folder, world)
        found = [n for n in names
                 if os.path.isfile(os.path.join(ROOT, folder, n + '.md'))]
        rows.append(
            '<tr><td class="num">%s</td><td>%s<br><span class="meta">%s</span></td>'
            '<td><a href="%s">.mcworld laden</a></td>'
            '<td><a href="%s">Texte ansehen</a></td></tr>'
            % (label.replace(' · ', '<br>'), topic,
               ('1 deutsches Tutorial' if len(found) == 1
                else '%d deutsche Tutorials' % len(found)) if found
               else 'noch ohne deutsche Tutorials',
               download_url(world_path), page))

        parts = ['<p class="crumbs"><a href="index.html">Start</a> → %s</p>' % label,
                 '<h1>%s</h1><p class="lead">%s</p>' % (topic, label),
                 '<p><a href="%s">Welt herunterladen (.mcworld)</a></p>'
                 % download_url(world_path)]
        if not found:
            parts.append('<p>Für diese Welt gibt es noch keine deutschen '
                         'Tutorial-Texte. Sie lädt im CodeBuilder weiterhin die '
                         'englischen Texte.</p>')
        for name in found:
            path = os.path.join(ROOT, folder, name + '.md')
            with open(path, encoding='utf-8-sig') as fh:
                text = fh.read()
            heading = (first_heading(text) or TITLES.get(name)
                       or name.replace('_', ' ').replace('-', ' ').capitalize())
            parts.append('<section class="card"><h2>%s</h2>%s'
                         '<p class="meta">CodeBuilder-Link: <code>%s</code></p>'
                         '</section>' % (html.escape(heading),
                                         render_md(text, skip_first_h1=True),
                                         html.escape(tutorial_link(folder, name))))
        with open(os.path.join(DOCS, page), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(layout('%s – %s' % (topic, SITE_NAME), '\n'.join(parts)))

    index = ['<h1>Minecraft Education: Coding Fundamentals auf Deutsch</h1>',
             '<p class="lead">Siebzehn Unterrichtswelten mit deutschen Texten: '
             'Weltnamen, Schilder, NPC-Dialoge und die Anleitungen im CodeBuilder. '
             'Für Minecraft Education.</p>',
             '<h2>Welten</h2>',
             '<table><thead><tr><th>Einheit</th><th>Thema</th><th>Welt</th>'
             '<th>Texte</th></tr></thead><tbody>',
             '\n'.join(rows),
             '</tbody></table>',
             '<h2>Welt in Minecraft Education öffnen</h2>',
             '<ol><li>Lade die <code>.mcworld</code>-Datei herunter.</li>'
             '<li>Öffne die Datei mit einem Doppelklick. Minecraft Education '
             'importiert die Welt.</li>'
             '<li>Starte die Welt und öffne den CodeBuilder mit <code>C</code>. '
             'Die Anleitung erscheint auf Deutsch.</li></ol>',
             '<h2>Deutsche Texte im CodeBuilder</h2>',
             '<p>Der CodeBuilder lädt seine Anleitungen aus einem GitHub-Repository. '
             'Die Welten in diesem Projekt zeigen deshalb auf dieses Repository:</p>',
             '<pre><code>https://minecraft.makecode.com/?ipc=1&amp;inGame=1&amp;lang=de'
             '&amp;noRunOnX=1\n#tutorial:github:%s/%s/1-1_de/agent-move</code></pre>'
             % (OWNER, REPO),
             '<p>Die Anleitung liegt als Markdown-Datei im Ordner der Lektion, '
             'zum Beispiel <code>1-1_de/agent-move.md</code>. Eine Änderung an '
             'dieser Datei ändert den Text in Minecraft. Das Werkzeug '
             '<code>tools/point_codebuilder.py</code> trägt die Links in die '
             'Welten ein.</p>',
             '<p>MakeCode lädt die Dateien aus einem Release des Repositories. '
             'Nach einem neuen Text ist deshalb ein neues Release nötig. Jedes '
             'Tutorial steht außerdem in der Dateiliste von <code>pxt.json</code>.</p>',
             '<h2>Aufbau des Projekts</h2>',
             '<ul><li><code>1-1_de</code> bis <code>1-6_de</code>, <code>2-1_de</code> bis <code>2-6_de</code>, '
             '<code>3-1_de</code>, <code>3-2_de</code>, <code>3-4_de</code> bis <code>3-6_de</code>: '
             'deutsche Welt und deutsche Anleitungen je Lektion (Block 3 Lektion 3 fehlt im Original)</li>'
             '<li>die <code>.mcworld</code>-Dateien im Hauptordner: englische Originale</li>'
             '<li><code>tools/</code>: Werkzeuge zum Übersetzen und Prüfen der Welten</li>'
             '<li><code>docs/</code>: diese Website</li></ul>',
             '<h2>Rechte</h2>',
             '<p>Die Welten stammen aus der Unterrichtsreihe „Coding Fundamentals“ '
             'von Minecraft Education (Mojang / ReWrite Media). Die deutschen '
             'Übersetzungen in diesem Projekt sind eine inoffizielle Arbeit für '
             'den Unterricht. Alle Rechte an den Originalinhalten bleiben bei den '
             'Rechteinhabern.</p>']
    with open(os.path.join(DOCS, 'index.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(layout(SITE_NAME, '\n'.join(index)))

    nojekyll = os.path.join(DOCS, '.nojekyll')
    if not os.path.exists(nojekyll):
        open(nojekyll, 'w').close()
    print('wrote %s/index.html and %d lesson page(s)' % (DOCS, len(LESSONS)))
    print('site: %s' % PAGES_URL)
    return 0


if __name__ == '__main__':
    sys.exit(build())
