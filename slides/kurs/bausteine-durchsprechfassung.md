# Durchsprechfassung: Die vier Bausteine

- Deck: `slides/kurs/bausteine.qmd` (gerendert `slides/kurs/bausteine.html`)
- Kurs und Teil: n8n-Grundlagen · Überblick
- Quellenstand: Quell-Commit 7ba9359 (mit lokalen Änderungen in slides/kurs)
- Folien: Hauptteil 1 Titelfolie und 2 Inhaltsfolien; kein Q&A- oder Reserveteil

## Titelfolie

- Folien-ID: `title-slide`
- Titel: Die vier Bausteine
- Untertitel: n8n-Grundlagen · Überblick

## 1. Der Trigger startet die Kette, der Workflow ist die ganze Kette

- Folien-ID: `trigger-workflow`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/bausteine/trigger-workflow.html` (aus `grafiken.py`)
- Kernaussage: Der Trigger startet die Kette. Der Workflow ist die ganze Kette.
- Sichtbare Inhalte: Eine Kette aus vier Schritten. Der erste Schritt, die Formular-Nachricht, ist der Trigger. Trigger gibt es zeitgesteuert, app-spezifisch oder manuell. Die gesamte Kette ist der Workflow.
- Klickschritte:
  - Ausgangsbild: die Kette vom Kontaktformular, vier Schritte.
  - Klick 1: Der erste Schritt ist der Trigger, er startet die Kette ohne Zutun. Trigger gibt es zeitgesteuert, app-spezifisch oder manuell zum Testen.
  - Klick 2: Die Klammer um alle Schritte ist der Workflow.
  - Klick 3: Kernaussage. Ein gespeicherter Workflow startet nicht von selbst, er braucht einen Trigger.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: die Kette vom Kontaktformular, vier Schritte. Klick 1: Der erste Schritt ist der Trigger, er startet die Kette ohne Zutun. Trigger gibt es zeitgesteuert, app-spezifisch oder manuell zum Testen. Klick 2: Die Klammer um alle Schritte ist der Workflow. Klick 3: Kernaussage. Ein gespeicherter Workflow startet nicht von selbst, er braucht einen Trigger. Überleitung: das zweite Paar, Node und Execution.
- Übergang: das zweite Paar, Node und Execution.

## 2. Eine Node ist ein Schritt, eine Execution ein ganzer Durchlauf

- Folien-ID: `node-execution`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/bausteine/node-execution.html` (aus `grafiken.py`)
- Kernaussage: Eine Node ist ein Schritt, eine Execution ein ganzer Durchlauf. n8n protokolliert jeden.
- Sichtbare Inhalte: Dieselbe Kette. Ein einzelner Schritt ist eine Node: Sie nimmt Daten an, führt eine Aktion aus und reicht das Ergebnis weiter. Darunter eine Liste von Executions, jeder Durchlauf eine Zeile, einer davon mit Fehler.
- Klickschritte:
  - Ausgangsbild: dieselbe Kette.
  - Klick 1: Ein einzelner Schritt ist eine Node, deutsch auch Knoten. Sie nimmt Daten vom vorigen Schritt an, führt eine Aktion aus und reicht das Ergebnis weiter.
  - Klick 2: Jeder vollständige Durchlauf ist eine Execution und steht als eigene Zeile in der Liste, mit Status; der dritte Durchlauf zeigt einen Fehler in einem Schritt.
  - Klick 3: Kernaussage. n8n protokolliert je Execution Eingangsdaten, Ergebnisse jeder Node und Fehler.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: dieselbe Kette. Klick 1: Ein einzelner Schritt ist eine Node, deutsch auch Knoten. Sie nimmt Daten vom vorigen Schritt an, führt eine Aktion aus und reicht das Ergebnis weiter. Klick 2: Jeder vollständige Durchlauf ist eine Execution und steht als eigene Zeile in der Liste, mit Status; der dritte Durchlauf zeigt einen Fehler in einem Schritt. Klick 3: Kernaussage. n8n protokolliert je Execution Eingangsdaten, Ergebnisse jeder Node und Fehler. Überleitung: Zurück in die Lektion, dort werden die vier Begriffe an neuen Beispielen geübt.
- Übergang: Zurück in die Lektion, dort werden die vier Begriffe an neuen Beispielen geübt.
