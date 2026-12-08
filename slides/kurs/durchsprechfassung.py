# Erzeugt je Deck eine Durchsprechfassung <deck>-durchsprechfassung.md aus decks.py und includes/.
# Aufruf: python3 durchsprechfassung.py (nach grafiken.py und decks.py)
import re, subprocess, html

def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True).stdout.strip()

commit = git('rev-parse', '--short', 'HEAD')
lokal = git('status', '--short', '.')
stand = f'Quell-Commit {commit}' + (' (mit lokalen Änderungen in slides/kurs)' if lokal else '')

def deck(name, title, teil, folien):
    out = [f'# Durchsprechfassung: {title}', '',
           f'- Deck: `slides/kurs/{name}.qmd` (gerendert `slides/kurs/{name}.html`)',
           f'- Kurs und Teil: n8n-Grundlagen · {teil}', f'- Quellenstand: {stand}',
           f'- Folien: Hauptteil 1 Titelfolie und {len(folien)} Inhaltsfolien; kein Q&A- oder Reserveteil', '',
           '## Titelfolie', '', f'- Folien-ID: `title-slide`', f'- Titel: {title}', f'- Untertitel: n8n-Grundlagen · {teil}', '']
    for i, (fid, titel, inc, notes) in enumerate(folien, 1):
        src = open('includes/' + inc).read()
        aria = html.unescape(re.search(r'aria-label="([^"]*)"', src).group(1))
        take = html.unescape(re.sub('<[^>]+>', '', re.search(r'as-takeaway[^>]*>(.*?)</p>', src, re.S).group(1)))
        teile = re.split(r'(?=Klick \d:)', notes.split('Überleitung:')[0])
        klicks = [teile[0].split('Ausgangsbild:')[-1].strip() and 'Ausgangsbild: ' + teile[0].split('Ausgangsbild:')[-1].strip()] + teile[1:]
        ueb = notes.split('Überleitung:')[1].strip() if 'Überleitung:' in notes else 'fehlt'
        out += [f'## {i}. {titel}', '', f'- Folien-ID: `{fid}`', f'- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/{inc}` (aus `grafiken.py`)',
                f'- Kernaussage: {take}', f'- Sichtbare Inhalte: {aria}', '- Klickschritte:']
        out += [f'  - {k.strip()}' for k in klicks] or ['  - fehlt']
        out += [f'- Sprechernotizen: {notes}', f'- Übergang: {ueb}', '']
    open(f'{name}-durchsprechfassung.md', 'w').write('\n'.join(out))

exec(open('decks.py').read().replace("exec(open('_bau.py').read())", ''))
print('Durchsprechfassungen geschrieben.')
