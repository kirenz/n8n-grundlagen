# Durchsprechfassung: Was n8n im Kern leistet

- Deck: `slides/kurs/orchestrierung.qmd` (gerendert `slides/kurs/orchestrierung.html`)
- Kurs und Teil: n8n-Grundlagen · Überblick
- Quellenstand: Quell-Commit 7ba9359 (mit lokalen Änderungen in slides/kurs)
- Folien: Hauptteil 1 Titelfolie und 2 Inhaltsfolien; kein Q&A- oder Reserveteil

## Titelfolie

- Folien-ID: `title-slide`
- Titel: Was n8n im Kern leistet
- Untertitel: n8n-Grundlagen · Überblick

## 1. n8n verbindet vorhandene Werkzeuge zu einem laufenden Ablauf

- Folien-ID: `schicht`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/orchestrierung/schicht.html` (aus `grafiken.py`)
- Kernaussage: n8n ersetzt keine Werkzeuge. Es verbindet sie zu einem laufenden Ablauf.
- Sichtbare Inhalte: Formular, Postfach und Tabelle sind vorhandene Werkzeuge. Darunter liegt n8n als Schicht mit drei Schritten: Eingang erkennen, Bestätigung senden, Zeile schreiben. Ein KI-Modell wird als externer Dienst angebunden.
- Klickschritte:
  - Ausgangsbild: Formular, Postfach und Tabelle als getrennte Werkzeuge.
  - Klick 1: Darunter liegt n8n als Schicht mit drei Schritten, Eingang erkennen, Bestätigung senden, Zeile schreiben; jeder Schritt spricht mit einem Werkzeug. Die Schritte werden im visuellen Editor zusammengeklickt, eigener Code ist möglich, aber nicht nötig.
  - Klick 2: Ein KI-Modell wird als externer Dienst angebunden, n8n ist selbst kein Modell, auch kein Code-Editor und kein Data Warehouse.
  - Klick 3: Kernaussage.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: Formular, Postfach und Tabelle als getrennte Werkzeuge. Klick 1: Darunter liegt n8n als Schicht mit drei Schritten, Eingang erkennen, Bestätigung senden, Zeile schreiben; jeder Schritt spricht mit einem Werkzeug. Die Schritte werden im visuellen Editor zusammengeklickt, eigener Code ist möglich, aber nicht nötig. Klick 2: Ein KI-Modell wird als externer Dienst angebunden, n8n ist selbst kein Modell, auch kein Code-Editor und kein Data Warehouse. Klick 3: Kernaussage. Überleitung: Was sich für das Team ändert.
- Übergang: Was sich für das Team ändert.

## 2. Mit n8n läuft jede Nachricht gleich, die Antwort bleibt beim Team

- Folien-ID: `vorher-nachher`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/orchestrierung/vorher-nachher.html` (aus `grafiken.py`)
- Kernaussage: Die zwei Handgriffe übernimmt n8n. Die inhaltliche Antwort bleibt beim Team.
- Sichtbare Inhalte: Gegenüberstellung von Hand und mit n8n: Eingang bemerken, bestätigen und eintragen, Ergebnis. Von Hand hängt alles von der Tagesform ab, mit n8n läuft jede Nachricht gleich.
- Klickschritte:
  - Ausgangsbild: drei Zeilen, Eingang bemerken, bestätigen und eintragen, Ergebnis.
  - Klick 1: Von Hand schaut jemand irgendwann ins Postfach, tippt und überträgt; das Ergebnis hängt von der Tagesform ab.
  - Klick 2: Mit n8n erkennt der Trigger jede Nachricht sofort, beide Schritte laufen automatisch, jede Nachricht wird gleich behandelt.
  - Klick 3: Kernaussage.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Zeilen, Eingang bemerken, bestätigen und eintragen, Ergebnis. Klick 1: Von Hand schaut jemand irgendwann ins Postfach, tippt und überträgt; das Ergebnis hängt von der Tagesform ab. Klick 2: Mit n8n erkennt der Trigger jede Nachricht sofort, beide Schritte laufen automatisch, jede Nachricht wird gleich behandelt. Klick 3: Kernaussage. Überleitung: Zurück in die Lektion, dort folgt die Einordnung eigener Vorhaben.
- Übergang: Zurück in die Lektion, dort folgt die Einordnung eigener Vorhaben.
