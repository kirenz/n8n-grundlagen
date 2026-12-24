# n8n-Grundlagen — Kurs-Mono-Repo

Mono-Repo für den Kurs **n8n-Grundlagen** auf der Lernplattform. Buch und Folien-Decks liegen zusammen, plus alle kursbegleitenden Ressourcen (Demo-Workflows, Hosting-Setup).

Der Kurs vermittelt das deterministische Fundament von n8n: Plattform einordnen, Instanz einrichten, ersten Workflow bauen. Der Aufbaukurs **KI-Agenten in n8n** (eigenes Repo `n8n-ai-agents`) setzt darauf auf.

## Struktur

```
.
├── _quarto.yml              # Buch-Build-Konfiguration
├── README.md                # diese Datei
├── references.bib           # Quellen für das Buch
├── book-theme.scss          # Buch-Theme (Plattform-Mirror-Look)
├── .gitignore
│
│  # — Buch (kanonische Quelle) —
├── index.qmd                # Willkommen
├── introduction.qmd         # Begriffs-Einführung
├── overview/                # Plattform und Auswahl
├── bpmn/                    # Prozesse mit BPMN beschreiben, Übung mit Lösung
├── first-workflows/         # Testzugang, Credentials, erster Workflow
├── beispiele/               # Fünf Beispiel-Workflows
├── agent-n8n/               # n8n mit einem Coding-Agenten
│
│  # — Slides —
├── slides/
│   ├── AGENTS.md            # Folienregeln: was gilt für welches Deck
│   ├── kurs/                # Aktuelle Kursdecks im Hausstil (README.md dort)
│   ├── ALTPROFIL.md         # Regeln für das alte Muster
│   ├── video-n8n-grundlagen.qmd  # Legacy-All-in-One-Deck, altes Muster
│   └── …                    # Vorlage, Patterns, Profile, Validator des alten Musters
│
│  # — Kursbegleitende Ressourcen —
├── infra/                   # Hosting-Setup für Demo-Instanzen
├── workflows/               # n8n-Workflows als JSON-Export
├── images/                  # Buch-Bilder (Diagramme, Screenshots)
├── d2/                      # D2-Diagramme im Bestand (Buch: 1, altes Videodeck)
└── scripts/                 # Bau-Skripte für Bilder, Diagramme und Workflows
```

## Stilwelten

| Welt | Wo | Stil | Regeln |
|---|---|---|---|
| Buch | Repo-Root + Modul-Verzeichnisse | **Wir-Form**, Callouts, Analogien | `./AGENTS.md` |
| Slides | `slides/kurs/` | **Indirekte Ansprache**, Hausstil KI-Grundlagen | `slides/AGENTS.md`, `slides/kurs/README.md` |

Der Stilwechsel beim Übertragen von Buch zu Slide ist Pflicht.

## Buch-First-Workflow

Pro Lesson:

1. **Buch-Kapitel schreiben** (im passenden Modul-Verzeichnis) — Wir-Form, mit Callouts
2. **Kursdeck bauen** in `slides/kurs/`: `grafiken.py`, dann `decks.py`, siehe `slides/kurs/README.md`
3. **Prüfen**: `python3 ~/code/slides-kit/scripts/check_deck.py slides/kurs/<deck>.qmd`

Keine Slide-Inhalte ohne entsprechendes Buch-Kapitel als Quelle.

## Bauen

### Buch

```bash
quarto render
open _book/index.html
```

Das Buch-Build erfasst nur die in `_quarto.yml` unter `project.render` aufgelisteten Pfade. Slides, `infra/`, `workflows/` und `scripts/` werden ausgelassen.

### Einzelnes Slide-Deck

```bash
cd slides/kurs && quarto render <deck>.qmd
```

## Lernplattform-Anbindung

Pro Lesson verweist die Plattform auf bis zu drei Quellen (alle Felder dürfen leer bleiben):

- `quarto_url` — HTML-Kapitel des Buches (`_book/<modul>/<lesson>.html`)
- `slide_url` — Reveal.js-Deck aus `slides/kurs/`, kopiert nach `kirenz/lernplattform`
- `youtube_video_id` — Videoaufzeichnung des Decks (manuell ergänzt)

## Lizenz

Inhalt: © Jan Kirenz, 2026.
