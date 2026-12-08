# Durchsprechfassung: Der erste Workflow

- Deck: `slides/kurs/erster-workflow.qmd` (gerendert `slides/kurs/erster-workflow.html`)
- Kurs und Teil: n8n-Grundlagen · Erste Workflows
- Quellenstand: Quell-Commit 7ba9359 (mit lokalen Änderungen in slides/kurs)
- Folien: Hauptteil 1 Titelfolie und 2 Inhaltsfolien; kein Q&A- oder Reserveteil

## Titelfolie

- Folien-ID: `title-slide`
- Titel: Der erste Workflow
- Untertitel: n8n-Grundlagen · Erste Workflows

## 1. Ein Item wandert durch fünf Stationen

- Folien-ID: `stationen`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/erster-workflow/stationen.html` (aus `grafiken.py`)
- Kernaussage: Ein Item wandert von Knoten zu Knoten. Ein Ausdruck in doppelten geschweiften Klammern liest seine Felder.
- Sichtbare Inhalte: Fünf Stationen von Start workflow manually bis Save table entry. Receive email erzeugt ein Item mit den Feldern sender, subject, text und received_at. Send confirmation liest die Adresse mit dem Ausdruck $json.sender aus dem direkt vorigen Knoten.
- Klickschritte:
  - Ausgangsbild: die fünf Stationen in der Reihenfolge des Datenflusses, der manuelle Trigger lavender.
  - Klick 1: Receive email erzeugt ein Item, einen Datensatz mit vier Feldern: sender, subject, text, received_at.
  - Klick 2: Send confirmation trägt bei To Email den Ausdruck {{ $json.sender }} ein; $json liest aus dem direkt vorigen Knoten.
  - Klick 3: Kernaussage. Ausdrücke stehen in doppelten geschweiften Klammern und werden beim Lauf ausgewertet.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: die fünf Stationen in der Reihenfolge des Datenflusses, der manuelle Trigger lavender. Klick 1: Receive email erzeugt ein Item, einen Datensatz mit vier Feldern: sender, subject, text, received_at. Klick 2: Send confirmation trägt bei To Email den Ausdruck {{ $json.sender }} ein; $json liest aus dem direkt vorigen Knoten. Klick 3: Kernaussage. Ausdrücke stehen in doppelten geschweiften Klammern und werden beim Lauf ausgewertet. Überleitung: Was passiert, wenn ein Knoten dazwischen liegt?
- Übergang: Was passiert, wenn ein Knoten dazwischen liegt?

## 2. Liegt ein Knoten dazwischen, braucht der Ausdruck den Knotennamen

- Folien-ID: `knotenname`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/erster-workflow/knotenname.html` (aus `grafiken.py`)
- Kernaussage: Liegt ein Knoten dazwischen, braucht der Ausdruck den Knotennamen. Darum jeden Knoten sofort umbenennen.
- Sichtbare Inhalte: Prepare table entry folgt auf Send confirmation. Der Ausdruck $json.sender liest aus Send confirmation, das Feld bleibt leer. Der Ausdruck mit dem Knotennamen Receive email liest den Absender gezielt aus dem richtigen Knoten.
- Klickschritte:
  - Ausgangsbild: dieselben Stationen, Prepare table entry braucht den Absender.
  - Klick 1: {{ $json.sender }} liest hier aus Send confirmation, dort gibt es kein Feld sender, die Spalte bleibt leer.
  - Klick 2: Der Ausdruck mit Knotennamen $('Receive email').item.json.sender liest gezielt aus Receive email.
  - Klick 3: Kernaussage; heißt der Knoten noch Edit Fields, findet der Ausdruck nichts, deshalb jeden Knoten sofort umbenennen.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: dieselben Stationen, Prepare table entry braucht den Absender. Klick 1: {{ $json.sender }} liest hier aus Send confirmation, dort gibt es kein Feld sender, die Spalte bleibt leer. Klick 2: Der Ausdruck mit Knotennamen $('Receive email').item.json.sender liest gezielt aus Receive email. Klick 3: Kernaussage; heißt der Knoten noch Edit Fields, findet der Ausdruck nichts, deshalb jeden Knoten sofort umbenennen. Überleitung: Zurück in die Lektion, dort wird der Workflow Schritt für Schritt gebaut.
- Übergang: Zurück in die Lektion, dort wird der Workflow Schritt für Schritt gebaut.
