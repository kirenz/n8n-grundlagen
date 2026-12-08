# Erzeugt die Klickgrafiken der Kursdecks in includes/. Aufruf: python3 grafiken.py
# Bildvokabular: Werkzeuge und Daten gelb, Trigger und KI lavender, Ergebnis mint, Warnung peach.
import os
from html import escape

LAV, MINT, PEACH, YEL, MUTED = '#b7bdf8', '#8bd5ca', '#f5a97f', '#eed49f', '#a9b1ce'


def t(x, y, s, cls='as-small', anchor='middle', style=''):
    st = f' style="{style}"' if style else ''
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{cls}"{st}>{escape(s)}</text>'


def box(x, y, w, h, lines, cls='as-tile', g='', big=None):
    """Kachel mit Titel (as-label) und optional Zeilen darunter."""
    out = [f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/>']
    cx = x + w / 2
    if big:
        out.append(t(cx, y + 44, big, 'as-label'))
        y0 = y + 76
    else:
        y0 = y + h / 2 - (len(lines) - 1) * 13 + 6
    for i, s in enumerate(lines):
        out.append(t(cx, y0 + i * 26, s))
    body = ''.join(out)
    return f'<g class="{g}">{body}</g>' if g else body


def arrow(x1, y1, x2, y2, color=MUTED, step=None, label=None, ly=-14):
    """Pfeil; mit step wird er im Klick N gezeichnet."""
    d = f'M{x1} {y1}L{x2 - 8 if x2 > x1 else x2 + 8 if x2 < x1 else x2} {y2 - 8 if y2 > y1 and x1 == x2 else y2}'
    if step:
        path = f'<path class="as-d{step}" pathLength="1" d="{d}" style="stroke:{color}"/>'
    else:
        path = f'<path d="{d}" style="fill:none;stroke:{color};stroke-width:3;stroke-linecap:round"/>'
    if x1 == x2:
        head = f'<polygon points="{x2},{y2} {x2 - 7},{y2 - 12} {x2 + 7},{y2 - 12}" style="fill:{color}"/>'
    elif x2 > x1:
        head = f'<polygon points="{x2},{y2} {x2 - 12},{y2 - 7} {x2 - 12},{y2 + 7}" style="fill:{color}"/>'
    else:
        head = f'<polygon points="{x2},{y2} {x2 + 12},{y2 - 7} {x2 + 12},{y2 + 7}" style="fill:{color}"/>'
    lab = t((x1 + x2) / 2, min(y1, y2) + ly, label, style=f'fill:{color}') if label else ''
    if step:
        return path + f'<g class="as-s{step}">{head}{lab}</g>'
    return path + head + lab


def chk(x, y, ok=True, g=''):
    col = MINT if ok else PEACH
    sym = '✓' if ok else '✗'
    c = f'<circle cx="{x}" cy="{y}" r="17" style="fill:none;stroke:{col};stroke-width:3"/>' + \
        f'<text x="{x}" y="{y + 8}" text-anchor="middle" style="fill:{col};font-size:22px;font-weight:700">{sym}</text>'
    return f'<g class="{g}">{c}</g>' if g else c


def grafik(datei, cls, aria, svg, takeaway, h=420):
    frag = ''.join(f'<span class="fragment as-f as-f{i}" data-fragment-index="{i - 1}"></span>' for i in (1, 2, 3))
    html = ('```{=html}\n'
            f'<div class="assist {cls}">\n{frag}\n'
            f'<svg viewBox="0 0 1200 {h}" role="img" aria-label="{escape(aria)}">\n{svg}\n</svg>\n'
            f'<p class="as-takeaway as-s3">{takeaway}</p>\n</div>\n```\n')
    os.makedirs(os.path.dirname('includes/' + datei), exist_ok=True)
    open('includes/' + datei, 'w').write(html)


# ---------------------------------------------------------------- 1 Was sich automatisieren lässt
s = [t(40, 26, 'MONTAG, 23 KUNDENMAILS · DREI SCHRITTE JE MAIL', 'as-kicker', 'start')]
for i, k in enumerate(['wiederkehrend', 'regelbasiert', 'digital erreichbar']):
    s.append(t(560 + i * 170, 70, k, 'as-small'))
rows = [('Eingang bestätigen', [1, 1, 1], 1), ('In die Tabelle eintragen', [1, 1, 1], 1),
        ('Inhaltlich antworten', [1, 0, 1], 2)]
for r, (name, oks, step) in enumerate(rows):
    y = 96 + r * 92
    s.append(box(40, y, 430, 72, [], 'k-file'))
    s.append(t(255, y + 44, name, 'as-label'))
    for i, ok in enumerate(oks):
        s.append(chk(560 + i * 170, y + 36, bool(ok), f'as-s{step} k-t{i + 1}'))
s.append(f'<g class="as-s1">{t(1180, 190, "fester Workflow", "as-small", "end", "fill:" + MINT)}</g>')
s.append(f'<g class="as-s2">{t(1180, 316, "bleibt beim Team", "as-small", "end", "fill:" + PEACH)}</g>')
s.append(f'<g class="as-s2">{t(560, 366, "Jede Antwort braucht ein Urteil im Einzelfall.", "as-small", "start", "fill:" + PEACH)}</g>')
grafik('automatisieren/merkmale.html', 'k-n8n', 'Drei Schritte aus dem Montagsbeispiel, geprüft an drei Merkmalen. Bestätigen und Eintragen erfüllen alle drei. Die inhaltliche Antwort ist nicht regelbasiert und bleibt beim Team.',
       ''.join(s), 'Geprüft wird <strong>jeder Schritt einzeln</strong>, nicht der ganze Ablauf.')

s = [t(40, 26, 'VIER MITTEL FÜR EINEN SCHRITT', 'as-kicker', 'start')]
cols = [('Feste Regel', ['bestätigen und', 'eintragen'], 'k-ok', 0),
        ('KI-Schritt', ['Beschwerde erkennen,', 'Entwurf schreiben'], 'k-chat-me', 1),
        ('Agent', ['Bestellstatus und', 'Kulanzregel prüfen'], 'k-chat-me', 2),
        ('Mensch', ['gibt den Vorschlag', 'frei oder nicht'], 'k-warn', 2)]
for i, (name, lines, cls, step) in enumerate(cols):
    x = 40 + i * 290
    inner = box(x, 60, 250, 180, lines, cls, big=name)
    s.append(f'<g class="as-s{step}{" k-t" + str(i) if step == 2 else ""}">{inner}</g>' if step else inner)
s.append(f'<g class="as-s1">{t(455, 280, "Der Ablauf drumherum bleibt fest.", "as-small")}</g>')
s.append(f'<g class="as-s2 k-t2">{t(745, 280, "wählt den Weg je Fall", "as-small")}</g>')
s.append(arrow(870, 150, 908, 150, PEACH, 2))
s.append(f'<g class="as-s2 k-t3">{t(1035, 280, "Ermessen mit Folgen", "as-small", style="fill:" + PEACH)}</g>')
s.append(f'<path class="as-d1" pathLength="1" d="M40 330H1110" style="stroke:{LAV}"/>')
s.append(f'<g class="as-s1">{t(40, 362, "fest", "as-small", "start")}{t(1110, 362, "Urteil im Einzelfall", "as-small", "end")}</g>')
grafik('automatisieren/mittel.html', 'k-n8n', 'Vier Mittel nebeneinander: feste Regel, KI-Schritt, Agent und Mensch. Der KI-Schritt bewertet Inhalte in einem festen Ablauf, der Agent wählt seinen Weg je Fall, der Mensch gibt Entscheidungen mit Folgen frei.',
       ''.join(s), 'Fehlt die feste Regel, ist der Schritt nicht verloren: Er braucht ein <strong>anderes Mittel</strong>.')

# ---------------------------------------------------------------- 2 Was n8n im Kern leistet
s = [t(40, 26, 'EIN ABLAUF FÜR DAS KONTAKTFORMULAR', 'as-kicker', 'start')]
for i, (n, sub) in enumerate([('Formular', 'Nachricht geht ein'), ('Postfach', 'sendet Mails'), ('Tabelle', 'hält Anfragen fest')]):
    s.append(box(40 + i * 400, 50, 300, 84, [sub], 'k-file', big=n))
s.append(f'<g class="as-s1"><rect x="40" y="200" width="1100" height="110" rx="18" class="k-folder" style="stroke:{LAV};fill:rgba(183,189,248,.07)"/>{t(240, 190, "N8N · ORCHESTRIERUNG", "as-kicker", "start")}</g>')
for i, n in enumerate(['Eingang erkennen', 'Bestätigung senden', 'Zeile schreiben']):
    x = 70 + i * 400
    s.append(f'<g class="as-s1 k-t{i + 1}">{box(x, 236, 240, 56, [n], "as-tile")}</g>')
    s.append(f'<path class="as-d1" pathLength="1" d="M{190 + i * 400} 236V134" style="stroke:{YEL}"/>')
    if i < 2:
        s.append(arrow(x + 240, 264, x + 400, 264, LAV, 1))
s.append(f'<g class="as-s2"><circle cx="1060" cy="372" r="30" fill="url(#k-orb)"/>{t(1000, 368, "KI-Modell als externer Dienst", "as-small", "end")}{t(1000, 394, "etwa OpenAI, Anthropic, Ollama", "as-small", "end")}</g>')
s.append(f'<path class="as-d2" pathLength="1" d="M1060 342V310" style="stroke:{LAV}"/>')
grafik('orchestrierung/schicht.html', 'k-n8n', 'Formular, Postfach und Tabelle sind vorhandene Werkzeuge. Darunter liegt n8n als Schicht mit drei Schritten: Eingang erkennen, Bestätigung senden, Zeile schreiben. Ein KI-Modell wird als externer Dienst angebunden.',
       '<defs><radialGradient id="k-orb" cx="35%" cy="30%"><stop offset="0" stop-color="#eef0ff"/><stop offset=".45" stop-color="#b7bdf8"/><stop offset="1" stop-color="#8bd5ca"/></radialGradient></defs>' + ''.join(s),
       'n8n ersetzt keine Werkzeuge. Es <strong>verbindet</strong> sie zu einem laufenden Ablauf.')

s = [t(330, 40, 'VON HAND', 'as-kicker'), t(880, 40, 'MIT N8N', 'as-kicker')]
rows = [('Eingang bemerken', 'irgendwann ins Postfach schauen', 'der Trigger erkennt jede Nachricht sofort'),
        ('Bestätigen, eintragen', 'tippen und übertragen', 'beide Schritte laufen automatisch'),
        ('Ergebnis', 'hängt von der Tagesform ab', 'läuft bei jeder Nachricht gleich')]
for r, (k, a, b) in enumerate(rows):
    y = 60 + r * 100
    s.append(t(130, y + 46, k, 'as-small'))
    s.append(f'<g class="as-s1 k-t{r + 1}">{box(240, y, 380, 78, [a], "k-warn")}</g>')
    s.append(f'<g class="as-s2 k-t{r + 1}">{box(670, y, 420, 78, [b], "k-ok")}</g>')
grafik('orchestrierung/vorher-nachher.html', 'k-n8n', 'Gegenüberstellung von Hand und mit n8n: Eingang bemerken, bestätigen und eintragen, Ergebnis. Von Hand hängt alles von der Tagesform ab, mit n8n läuft jede Nachricht gleich.',
       ''.join(s), 'Die zwei Handgriffe übernimmt n8n. Die <strong>inhaltliche Antwort</strong> bleibt beim Team.')

# ---------------------------------------------------------------- 3 Die vier Bausteine
CHAIN = ['Formular-Nachricht', 'Bestätigung senden', 'Daten aufbereiten', 'Zeile schreiben']


def kette(y, hi=None, hicls='k-chat-me', g=None):
    out = []
    for i, n in enumerate(CHAIN):
        x = 40 + i * 290
        cls = hicls if hi == i else 'as-tile'
        out.append(box(x, y, 240, 70, [n], cls))
        if i < 3:
            out.append(arrow(x + 240, y + 35, x + 290, y + 35))
    return ''.join(out)


s = [t(40, 26, 'EINE KETTE OHNE HANDARBEIT', 'as-kicker', 'start'), kette(120)]
s.append(f'<g class="as-s1"><rect x="40" y="120" width="240" height="70" rx="14" style="fill:rgba(183,189,248,.14);stroke:{LAV};stroke-width:3"/>{t(160, 100, "Trigger", "as-label", style="fill:" + LAV)}</g>')
s.append(f'<g class="as-s1 k-t2">{t(160, 236, "zeitgesteuert", "as-small")}{t(160, 262, "app-spezifisch", "as-small")}{t(160, 288, "manuell zum Testen", "as-small")}</g>')
s.append(f'<path class="as-d2" pathLength="1" d="M330 330V352H1160V330" style="stroke:{MINT}"/>')
s.append(f'<g class="as-s2">{t(745, 390, "Workflow: die ganze Kette", "as-label", style="fill:" + MINT)}</g>')
grafik('bausteine/trigger-workflow.html', 'k-n8n', 'Eine Kette aus vier Schritten. Der erste Schritt, die Formular-Nachricht, ist der Trigger. Trigger gibt es zeitgesteuert, app-spezifisch oder manuell. Die gesamte Kette ist der Workflow.',
       ''.join(s), 'Der <strong>Trigger</strong> startet die Kette. Der <strong>Workflow</strong> ist die ganze Kette.')

s = [t(40, 26, 'DIESELBE KETTE, GENAUER BETRACHTET', 'as-kicker', 'start'), kette(60)]
s.append(f'<g class="as-s1"><rect x="620" y="60" width="240" height="70" rx="14" style="fill:rgba(238,212,159,.10);stroke:{YEL};stroke-width:3"/>{t(740, 160, "Node: nimmt Daten an, führt eine Aktion aus,", "as-small")}{t(740, 184, "reicht das Ergebnis weiter", "as-small")}</g>')
s.append(f'<g class="as-s2">{t(40, 236, "EXECUTIONS · JEDER DURCHLAUF EINE ZEILE", "as-kicker", "start")}</g>')
for i, (st, ok, z) in enumerate([('Durchlauf 1', 1, 'erfolgreich'), ('Durchlauf 2', 1, 'erfolgreich'), ('Durchlauf 3', 0, 'Fehler in „Zeile schreiben“')]):
    y = 252 + i * 50
    col = MINT if ok else PEACH
    s.append(f'<g class="as-s2 k-t{i + 1}"><rect x="40" y="{y}" width="1120" height="40" rx="10" class="as-tile"/>{t(60, y + 27, st, "as-small", "start")}<circle cx="300" cy="{y + 20}" r="8" style="fill:{col}"/>{t(320, y + 27, z, "as-small", "start", "fill:" + col)}{t(1140, y + 27, "Eingangsdaten · Ergebnis je Node", "as-small", "end")}</g>')
grafik('bausteine/node-execution.html', 'k-n8n', 'Dieselbe Kette. Ein einzelner Schritt ist eine Node: Sie nimmt Daten an, führt eine Aktion aus und reicht das Ergebnis weiter. Darunter eine Liste von Executions, jeder Durchlauf eine Zeile, einer davon mit Fehler.',
       ''.join(s), 'Eine <strong>Node</strong> ist ein Schritt, eine <strong>Execution</strong> ein ganzer Durchlauf. n8n protokolliert jeden.')

# ---------------------------------------------------------------- 4 Abrechnung
s = [t(40, 26, 'EIN DURCHLAUF EINES WORKFLOWS MIT 50 SCHRITTEN', 'as-kicker', 'start')]
for i in range(50):
    x = 40 + (i % 25) * 44
    y = 50 + (i // 25) * 44
    s.append(f'<rect x="{x}" y="{y}" width="34" height="34" rx="7" class="as-tile"/>')
s.append('<g class="as-s1">')
for i in range(50):
    x = 40 + (i % 25) * 44
    y = 50 + (i // 25) * 44
    s.append(f'<rect x="{x}" y="{y}" width="34" height="34" rx="7" style="fill:rgba(245,169,127,.25);stroke:{PEACH};stroke-width:2"/>')
s.append(t(40, 186, 'Zapier, Make: pro Task', 'as-label', 'start') + t(1140, 186, '50 Einheiten', 'as-label', 'end', 'fill:' + PEACH))
s.append(t(40, 214, 'Jeder ausgeführte Schritt zählt.', 'as-small', 'start') + '</g>')
s.append(f'<path class="as-d2" pathLength="1" d="M40 262V280H1130V262" style="stroke:{MINT}"/>')
s.append(f'<g class="as-s2">{t(40, 326, "n8n: pro Execution", "as-label", "start")}{t(1140, 326, "1 Einheit", "as-label", "end", "fill:" + MINT)}{t(40, 354, "Ein vollständiger Durchlauf zählt einmal, egal wie viele Schritte.", "as-small", "start")}</g>')
grafik('abrechnung/task-execution.html', 'k-n8n', 'Ein Durchlauf mit 50 Schritten. Bei Zapier und Make zählt jeder Schritt als Task, also 50 Einheiten. n8n zählt den ganzen Durchlauf als eine Execution.',
       ''.join(s), 'Pro Task lohnt es, Schritte zusammenzufassen. Pro Execution spielt die <strong>Schrittzahl</strong> für die Kosten keine Rolle.')

s = [t(40, 26, 'WORAUF DIE WAHL NOCH ANKOMMT', 'as-kicker', 'start')]
cards = [('Betrieb', ['Selbst betreiben geht nur', 'mit n8n, Zapier und Make', 'laufen nur in der Cloud'], 1),
         ('KI-Knoten', ['bei n8n Standard,', 'sonst oft zugekauft;', 'dort flachere Lernkurve'], 2),
         ('Gesamtaufwand', ['Einarbeitung, Pflege', 'und Umzug zählen', 'zu den Lizenzkosten dazu'], 3)]
for i, (k, lines, step) in enumerate(cards):
    x = 40 + i * 380
    s.append(f'<g class="as-s{step}">{box(x, 60, 340, 220, lines, "k-ok" if step == 3 else "as-tile", big=k)}</g>')
s.append(f'<g class="as-s1">{t(40, 330, "Lizenzkosten", "as-label", "start")}{t(40, 358, "sind der sichtbarste Posten, aber nur einer.", "as-small", "start")}</g>')
grafik('abrechnung/wahl.html', 'k-n8n', 'Drei weitere Kriterien neben der Abrechnung: Betrieb, denn selbst betreiben lässt sich nur n8n; KI-Knoten, bei n8n Standard; und der Gesamtaufwand aus Einarbeitung, Pflege und Umzug.',
       ''.join(s), 'Kurze Workflows laufen auch pro Task wirtschaftlich. Entscheidend ist der <strong>Gesamtaufwand</strong>.')

# ---------------------------------------------------------------- 5 Betrieb
s = [t(40, 26, 'WER BETREIBT DIE TECHNIK?', 'as-kicker', 'start')]
forms = [('Cloud', 'n8n betreibt die Instanz', ['Start in Minuten,', 'keine Wartung'], 1, 'k-ok'),
         ('Managed Hosting', 'ein Anbieter betreibt', ['Ihre eigene Instanz,', 'ohne eigene Server-Pflege'], 2, 'k-ok'),
         ('Self-Hosted', 'Ihr Team betreibt', ['Updates, Backups,', 'Zertifikate, Monitoring'], 2, 'k-warn')]
for i, (k, who, lines, step, cls) in enumerate(forms):
    x = 40 + i * 380
    s.append(t(x + 170, 70, k, 'as-label'))
    s.append(f'<g class="as-s{step}{" k-t2" if i == 2 else ""}">{box(x, 90, 340, 160, lines, cls, big=who)}</g>')
    s.append(box(x, 280, 340, 64, ['Workflows baut Ihr Team'], 'k-file'))
s.append(f'<g class="as-s1">{t(210, 380, "Der Kurs nutzt die kostenlose Testphase.", "as-small", style="fill:" + MINT)}</g>')
grafik('betrieb/drei-wege.html', 'k-n8n', 'Drei Betriebsformen. Cloud: n8n betreibt die Instanz. Managed Hosting: ein Anbieter betreibt die eigene Instanz. Self-Hosted: das eigene Team kümmert sich um Updates, Backups, Zertifikate und Monitoring. Die Workflows baut in jedem Fall das eigene Team.',
       ''.join(s), 'Die Software ist dieselbe. Der Unterschied liegt darin, <strong>wer die Technik betreibt</strong>.')

s = [t(40, 26, 'DREI LEITFRAGEN VOR DER TECHNIK', 'as-kicker', 'start')]
qs = [('Volumen', ['Cloud: Kosten steigen', 'mit den Executions.', 'Eigene Instanz: Server-', 'kosten bleiben gleich.'], 1),
      ('Datensouveränität', ['Wo dürfen die Daten', 'verarbeitet werden?', 'EU-Rechenzentren', 'erleichtern die DSGVO.'], 2),
      ('IT-Kapazität', ['Ohne IT: Cloud oder', 'Managed Hosting.', 'Ungepflegtes Self-Hosting', 'wird zum Risiko.'], 3)]
for i, (k, lines, step) in enumerate(qs):
    x = 40 + i * 380
    s.append(t(x + 170, 70, f'{i + 1}. {k}', 'as-label'))
    s.append(f'<g class="as-s{step}">{box(x, 90, 340, 200, lines, "k-warn" if step == 3 else "as-tile")}</g>')
grafik('betrieb/leitfragen.html', 'k-n8n', 'Drei Leitfragen: Volumen, Datensouveränität und IT-Kapazität. In der Cloud steigen die Kosten mit den Executions. EU-Rechenzentren erleichtern die DSGVO. Ohne IT-Kapazität passen Cloud oder Managed Hosting.',
       ''.join(s), 'Erst die drei Fragen klären, dann die <strong>Betriebsform</strong> wählen. Ein späterer Umzug bleibt möglich.')

# ---------------------------------------------------------------- 6 Zugangsdaten
s = [t(40, 26, 'EIN WORKFLOW SPRICHT MIT DREI DIENSTEN', 'as-kicker', 'start')]
nodes = [('Postfach lesen', 'App-Passwort', 'nur für n8n, einzeln widerrufbar'),
         ('Mail senden', 'OAuth', 'Anmeldung beim Anbieter, begrenzter Zugriff'),
         ('Text mit Gemini', 'API-Schlüssel', 'wirkt wie ein Passwort')]
for i, (n, art, sub) in enumerate(nodes):
    y = 50 + i * 110
    s.append(box(40, y, 280, 76, [n], 'as-tile'))
    s.append(f'<g class="as-s1 k-t{i + 1}"><rect x="520" y="{y}" width="200" height="76" rx="14" class="k-file"/><circle cx="560" cy="{y + 38}" r="11" class="as-icon"/><path d="M571 {y + 38}H604M594 {y + 38}V{y + 50}" class="as-icon"/>{t(666, y + 45, "Credential", "as-small")}</g>')
    s.append(arrow(320, y + 38, 516, y + 38, YEL, 1))
    s.append(f'<g class="as-s2 k-t{i + 1}">{t(760, y + 32, art, "as-label", "start")}{t(760, y + 60, sub, "as-small", "start")}</g>')
s.append(f'<g class="as-s1">{t(620, 400, "getrennt vom Workflow gespeichert", "as-small", style="fill:" + YEL)}</g>')
grafik('zugangsdaten/arten.html', 'k-n8n', 'Drei Knoten eines Workflows greifen auf getrennt gespeicherte Credentials zu: das Postfach mit einem App-Passwort, der Mailversand mit OAuth und Gemini mit einem API-Schlüssel.',
       ''.join(s), 'Credentials liegen <strong>getrennt vom Workflow</strong>, sind mehrfach nutzbar und lassen sich widerrufen.')

s = [t(40, 26, 'DREI REGELN FÜR DEN SICHEREN UMGANG', 'as-kicker', 'start')]
rules = [('Kein Hauptpasswort im Workflow', 'App-Passwort, OAuth oder API-Schlüssel verwenden', 1),
         ('So wenig Rechte wie möglich', 'nur das, was der konkrete Workflow braucht (Least Privilege)', 2),
         ('Test und Produktion trennen', 'Testkonten und Testtabellen schützen echte Kundendaten', 3)]
for i, (k, sub, step) in enumerate(rules):
    y = 50 + i * 104
    s.append(f'<g class="as-s{step}"><rect x="40" y="{y}" width="1120" height="84" rx="14" class="k-ok"/>{t(120, y + 52, str(i + 1), "as-label", style="fill:" + MINT)}{t(180, y + 38, k, "as-label", "start")}{t(180, y + 66, sub, "as-small", "start")}</g>')
s.append(f'<g class="as-s3">{t(40, 396, "Eine kompromittierte Instanz kann Mail, CRM und Datenbanken öffnen.", "as-small", "start", "fill:" + PEACH)}</g>')
grafik('zugangsdaten/regeln.html', 'k-n8n', 'Drei Regeln: kein Hauptpasswort im Workflow, so wenig Rechte wie möglich, Test und Produktion trennen.',
       ''.join(s), 'Credentials wie echte Schlüssel behandeln: <strong>begrenzen, dokumentieren, bei Verdacht widerrufen</strong>.')

# ---------------------------------------------------------------- 7 Der erste Workflow
ST = ['Start workflow manually', 'Receive email', 'Send confirmation', 'Prepare table entry', 'Save table entry']


def stationen(y, hi=()):
    out = []
    for i, n in enumerate(ST):
        x = 30 + i * 232
        cls = 'k-chat-me' if i == 0 else 'as-tile'
        out.append(f'<rect class="{cls}" x="{x}" y="{y}" width="200" height="70" rx="14"/>')
        w = n.split(' ')
        if len(w) > 2:
            out.append(t(x + 100, y + 30, ' '.join(w[:2]), 'as-small') + t(x + 100, y + 54, ' '.join(w[2:]), 'as-small'))
        else:
            out.append(t(x + 100, y + 42, n, 'as-small', style='fill:#eef0ff'))
        if i < 4:
            out.append(arrow(x + 200, y + 35, x + 232, y + 35))
    return ''.join(out)


s = [t(30, 26, 'DER ERSTE WORKFLOW · FÜNF STATIONEN', 'as-kicker', 'start'), stationen(50)]
s.append(f'<g class="as-s1"><rect x="262" y="150" width="300" height="150" rx="14" class="k-file"/>{t(282, 176, "ITEM", "as-kicker", "start")}')
for i, f in enumerate(['sender', 'subject', 'text', 'received_at']):
    s.append(t(282, 206 + i * 26, f, 'as-mono', 'start'))
s.append('</g>')
s.append(f'<path class="as-d1" pathLength="1" d="M362 120V150" style="stroke:{YEL}"/>')
s.append(f'<g class="as-s2"><rect x="600" y="150" width="560" height="100" rx="14" class="k-ok"/>{t(620, 186, "To Email in Send confirmation:", "as-small", "start")}{t(620, 222, "{{ $json.sender }}", "as-mono", "start", "fill:" + MINT + ";font-size:22px")}</g>')
s.append(f'<path class="as-d2" pathLength="1" d="M480 150V128H594V120" style="stroke:{MINT}"/>')
s.append(f'<g class="as-s2">{t(880, 290, "liest aus dem direkt vorigen Knoten", "as-small", style="fill:" + MINT)}</g>')
grafik('erster-workflow/stationen.html', 'k-n8n', 'Fünf Stationen von Start workflow manually bis Save table entry. Receive email erzeugt ein Item mit den Feldern sender, subject, text und received_at. Send confirmation liest die Adresse mit dem Ausdruck $json.sender aus dem direkt vorigen Knoten.',
       ''.join(s), 'Ein <strong>Item</strong> wandert von Knoten zu Knoten. Ein Ausdruck in doppelten geschweiften Klammern liest seine Felder.')

AUSDRUCK = "{{ $('Receive email').item.json.sender }}"
s = [t(30, 26, 'PREPARE TABLE ENTRY BRAUCHT DEN ABSENDER', 'as-kicker', 'start'), stationen(50)]
s.append(f'<path class="as-d1" pathLength="1" d="M826 120V150H594V120" style="stroke:{PEACH}"/>')
s.append(f'<g class="as-s1"><rect x="40" y="190" width="540" height="96" rx="14" class="k-warn"/>{t(60, 226, "{{ $json.sender }}", "as-mono", "start", "fill:" + PEACH + ";font-size:22px")}{t(60, 262, "liest aus Send confirmation: sender bleibt leer", "as-small", "start")}</g>')
s.append(f'<path class="as-d2" pathLength="1" d="M826 120V170H362V120" style="stroke:{MINT}"/>')
s.append(f'<g class="as-s2"><rect x="620" y="190" width="540" height="96" rx="14" class="k-ok"/>{t(640, 226, AUSDRUCK, "as-mono", "start", "fill:" + MINT + ";font-size:20px")}{t(640, 262, "liest gezielt aus Receive email", "as-small", "start")}</g>')
s.append(f'<g class="as-s3">{t(40, 336, "Heißt der Knoten noch „Edit Fields“, findet der Ausdruck nichts.", "as-small", "start", "fill:" + PEACH)}</g>')
grafik('erster-workflow/knotenname.html', 'k-n8n', 'Prepare table entry folgt auf Send confirmation. Der Ausdruck $json.sender liest aus Send confirmation, das Feld bleibt leer. Der Ausdruck mit dem Knotennamen Receive email liest den Absender gezielt aus dem richtigen Knoten.',
       ''.join(s), 'Liegt ein Knoten dazwischen, braucht der Ausdruck den <strong>Knotennamen</strong>. Darum jeden Knoten sofort umbenennen.')
print('Grafiken geschrieben.')
