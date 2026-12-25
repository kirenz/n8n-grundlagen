# AGENTS.md: n8n-Grundlagen

Kurs-Repo für „n8n-Grundlagen“ auf der Lernplattform: Plattform einordnen, BPMN, Instanz einrichten, erster Workflow, Beispiele. Der Aufbaukurs „KI-Agenten in n8n“ liegt in `n8n-ai-agents`. Ordner und Befehle stehen in `README.md`, die Kapitelreihenfolge in `_quarto.yml`.

Feld- und Knotennamen, Expressions, Beispieldaten und Workflow-Exporte regelt der Skill `n8n-kurs-konventionen`. Vor jeder Arbeit an Kapiteln, Workflows oder Decks laden. Widerspricht ein anderes Dokument im Repo dieser Datei, gilt diese Datei.

## Welche Regeln wo gelten

| Ordner | Inhalt | Regeln |
|---|---|---|
| Modulordner, `*.qmd` im Root | Buch, kanonische Quelle der Inhalte | „Buchstil“ und „Hands-on-Kapitel“ unten |
| `slides/kurs/` | aktuelle Kursdecks im Hausstil, eines je Lektion | `slides/kurs/README.md` und „Folien aus slides-kit“ unten |
| `slides/` sonst | altes Muster, darunter `video-n8n-grundlagen.qmd` | `slides/AGENTS.md` |

**Buch zuerst:** erst das Kapitel, dann das Deck daraus. Keine Folie ohne Buchkapitel als Quelle.

**Veröffentlichung:** Jeder Push auf `main` rendert das Buch und stellt es auf GitHub Pages (`.github/workflows/publish.yml`). Die Lernplattform bettet diese Fassung ein.

## Buchstil

- **Stimme:** Vor dem Schreiben oder Überarbeiten von Kapiteltext den Skill `kurs-stimme` laden (Repo `kirenz/agents-skills`: Satzbau, KI-Marker, Redaktions-Pass). Wo er den Punkten hier widerspricht, gelten diese.
- **Wir-Form** im sichtbaren Text („Wir öffnen den Editor …“), daneben beschreibende Sätze ohne Anrede („Drei Knoten reichen für den Anfang“). Kein du, kein Sie, kein „man“. Folien und Sprechernotizen sind indirekt formuliert, beim Übertragen also bewusst umschreiben.
- **Eine Lektion = ein Kapitel**, 5 bis 15 Minuten Lernzeit, ein H1 und ein Konzept. Mit einem zweiten Konzept oder einem Begriff samt drei Anwendungsfällen sind es zwei Lektionen. Slugs in kebab-case, beschreibend, ohne `modul-01` oder `lesson-01`.
- **Callouts:** `.callout-tip` für Faustregeln und Analogien (längere mit `collapse="true"`), `.callout-note` für Hintergrund und Querverweise, `.callout-important` für Sicherheit und häufige Fallstricke. Höchstens fünf je Kapitel, sonst das Kapitel teilen. Ein Titel ist bei `tip` und `important` Pflicht, bei `note` empfohlen.
- **Analogien** aus dem Berufsalltag (Werkstatt, Bibliothek, Büro, Küche, Labor, Kontrollraum), eine je Hauptbegriff. Keine Märchen, Mythologie oder Zauberei, keine Cartoon-Tiere oder vermenschlichten Objekte, keine Superhelden, Videospiele oder Kindergarten-Beispiele, kein „cute“-Stil.
- **Code** wird direkt danach erklärt, als Liste („Erläuterung:“) oder im Callout.
- **Ton** sachlich, ohne Superlative und Werbesprache. Englische Begriffe nur, wenn sie der etablierte Fachbegriff sind, und dann im selben Satz erklärt. Emojis nur als Status in Tabellen (✅ 🟡).
- **Nur im Deck, nie im Buch:** `::: {.notes}`, Reveal.js-Klassen wie `.stage`, `.fragment`, `.codewindow`, `.key-badge` und Bild-Prompts (`<!-- image: … -->`).

## Hands-on-Kapitel

Wird im Kapitel etwas selbst gebaut, gilt diese Reihenfolge der Abschnitte:

1. Einleitung in ein bis zwei Sätzen, Anknüpfung an das vorige Kapitel
2. `## Zielbild`: Bild des fertigen Ergebnisses, kurze Liste der Stationen
3. `## Schnellstart per Import` (optional): Verweis auf die JSON- oder Code-Datei, als alternativer Einstieg vor dem Bauteil
4. `## Schritt für Schritt selbst bauen`: Vorbereitung, dann `### Schritt 1`, `### Schritt 2` und so weiter
5. `## Fehler diagnostizieren`: Tabelle mit Symptom, wahrscheinlicher Ursache und nächstem Prüfschritt
6. `## Kontrollpunkt für Modul XX`: Lernziele als Liste, Verb im Infinitiv

- **Theorie** (Begriffe, Vergleichstabellen, „Wann das eine, wann das andere?“) steht im Callout neben dem passenden Schritt, lange Fassungen mit `collapse="true"`. Kein Theorieabschnitt vor dem ersten Schritt und kein eigenes Konzeptkapitel, wenn der Stoff in einen Callout passt.
- **Kein Vorgriff** auf spätere Kapitel, auch kein Abschnitt „Wie es weitergeht“. Solche Verweise veralten, sobald sich die Reihenfolge ändert. Was später wieder aufgenommen wird, wird dort beschrieben.
- **Vorbild** für den Aufbau: `first-workflows/first-workflow.qmd`.

## Abbildungen

Neue Abbildungen entstehen als SVG aus Python-Skripten ohne Abhängigkeiten, eines je Buchteil (`scripts/build_*.py`). Ausnahme sind die BPMN-Diagramme unter `images/bpmn/`, das sind Exporte aus bpmn-js. Text oder Aufbau im Skript ändern und neu erzeugen, die SVG nie von Hand bearbeiten. Stil und Farbwerte stehen im Kopf von `scripts/build_agent_figures.py`: weißer Grund, Inter, Akzent `#0052ff`, Schrift mindestens 16 px, Titel 20 px, Grün und Rot nur für Richtig und Falsch, Gelb für Rückfragen und Vorsicht. Nachgezeichnete n8n-Ansichten kommen aus `scripts/n8n_darstellung.py` und tragen den Hinweis „Darstellung nach n8n, kein Screenshot“.

**D2 nur noch im Bestand:** `d2/n8n-orchestrierung.d2` im Buch und die Diagramme des alten Videodecks. Quelle ändern, mit `scripts/render_d2.sh` rendern (erfasst nur Dateien direkt in `d2/`), Farben beibehalten: Knoten weiß mit Rahmen `#e4e4e7`, Kanten `#a1a1aa`, genau ein Akzentknoten in `#18181b` mit Schrift `#fafafa`, höchstens sechs Knoten.

## Prüfen

`quarto render` läuft ohne Fehler, Warnungen inhaltlich ansehen. `scripts/generate_slides.py` ist hier ohne Funktion: Die Modulliste stammt aus dem früheren Gesamtkurs. Kursdecks entstehen über `slides/kurs/grafiken.py` und `slides/kurs/decks.py`.

<!-- slides-kit:start -->
## Folien aus slides-kit

Alle Decks in diesem Repo entstehen nach `kirenz/slides-kit` (lokal `~/code/slides-kit`). Dieser Abschnitt wird dort gepflegt (`scripts/repo_verweis.py`), hier nicht von Hand ändern.

1. Lies in slides-kit `AGENTS.md` und `auftraggeber.md` und lade den Skill `slide-design`.
2. Nutze zuerst die vorhandenen Templates und Vorlagen, statt neu zu bauen: Folienkatalog `katalog/README.md`, Animationen und Simulationen in `includes/` (Übersicht `includes/README.md`), Einzelfolien in `library/`, fertige Decks als Muster in `presentations/`.
3. Lege ein neues Deck mit `bash ~/code/slides-kit/scripts/neues_deck.sh <zielordner> <deckname> [baustein ...]` an.
4. Halte im `storyboard.md` neben dem Deck „Katalog geprüft“ mit Datum und je Folie die Herkunft fest („übernommen aus“, „angepasst aus“ oder „neu, weil“).
5. Prüfe das Deck mit `python3 ~/code/slides-kit/scripts/check_deck.py <deck.qmd>` und behebe alle Befunde.
<!-- slides-kit:end -->
