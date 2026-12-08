# Durchsprechfassung: Pro Execution statt pro Task

- Deck: `slides/kurs/abrechnung.qmd` (gerendert `slides/kurs/abrechnung.html`)
- Kurs und Teil: n8n-Grundlagen · Überblick
- Quellenstand: Quell-Commit 7ba9359 (mit lokalen Änderungen in slides/kurs)
- Folien: Hauptteil 1 Titelfolie und 2 Inhaltsfolien; kein Q&A- oder Reserveteil

## Titelfolie

- Folien-ID: `title-slide`
- Titel: Pro Execution statt pro Task
- Untertitel: n8n-Grundlagen · Überblick

## 1. Zapier und Make zählen Schritte, n8n zählt Durchläufe

- Folien-ID: `task-execution`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/abrechnung/task-execution.html` (aus `grafiken.py`)
- Kernaussage: Pro Task lohnt es, Schritte zusammenzufassen. Pro Execution spielt die Schrittzahl für die Kosten keine Rolle.
- Sichtbare Inhalte: Ein Durchlauf mit 50 Schritten. Bei Zapier und Make zählt jeder Schritt als Task, also 50 Einheiten. n8n zählt den ganzen Durchlauf als eine Execution.
- Klickschritte:
  - Ausgangsbild: ein Durchlauf eines Workflows mit 50 Schritten.
  - Klick 1: Klassische Anbieter wie Zapier und Make rechnen pro Task ab, jeder ausgeführte Schritt zählt, also 50 Einheiten für diesen einen Durchlauf.
  - Klick 2: n8n rechnet pro Execution ab, der ganze Durchlauf zählt einmal.
  - Klick 3: Kernaussage, die Abrechnungslogik formt das Design. Preise ändern sich regelmäßig und stehen deshalb nicht auf der Folie; die Lektion nennt die Größenordnung.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: ein Durchlauf eines Workflows mit 50 Schritten. Klick 1: Klassische Anbieter wie Zapier und Make rechnen pro Task ab, jeder ausgeführte Schritt zählt, also 50 Einheiten für diesen einen Durchlauf. Klick 2: n8n rechnet pro Execution ab, der ganze Durchlauf zählt einmal. Klick 3: Kernaussage, die Abrechnungslogik formt das Design. Preise ändern sich regelmäßig und stehen deshalb nicht auf der Folie; die Lektion nennt die Größenordnung. Überleitung: worauf die Wahl außerdem ankommt.
- Übergang: worauf die Wahl außerdem ankommt.

## 2. Neben der Abrechnung zählen Betrieb, KI-Knoten und Gesamtaufwand

- Folien-ID: `wahl`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/abrechnung/wahl.html` (aus `grafiken.py`)
- Kernaussage: Kurze Workflows laufen auch pro Task wirtschaftlich. Entscheidend ist der Gesamtaufwand.
- Sichtbare Inhalte: Drei weitere Kriterien neben der Abrechnung: Betrieb, denn selbst betreiben lässt sich nur n8n; KI-Knoten, bei n8n Standard; und der Gesamtaufwand aus Einarbeitung, Pflege und Umzug.
- Klickschritte:
  - Ausgangsbild: Lizenzkosten als sichtbarster Posten.
  - Klick 1: Betrieb, selbst betreiben lässt sich nur n8n, Zapier und Make laufen ausschließlich in der Cloud.
  - Klick 2: KI-Knoten sind bei n8n Standard und bei klassischen Anbietern oft zugekauft, dort ist die Lernkurve flacher.
  - Klick 3: Gesamtaufwand aus Einarbeitung, Pflege und Umzug, mit Kernaussage.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: Lizenzkosten als sichtbarster Posten. Klick 1: Betrieb, selbst betreiben lässt sich nur n8n, Zapier und Make laufen ausschließlich in der Cloud. Klick 2: KI-Knoten sind bei n8n Standard und bei klassischen Anbietern oft zugekauft, dort ist die Lernkurve flacher. Klick 3: Gesamtaufwand aus Einarbeitung, Pflege und Umzug, mit Kernaussage. Überleitung: Zurück in die Lektion, dort wird gerechnet.
- Übergang: Zurück in die Lektion, dort wird gerechnet.
