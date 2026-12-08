# Durchsprechfassung: Cloud, Self-Hosted oder Managed?

- Deck: `slides/kurs/betrieb.qmd` (gerendert `slides/kurs/betrieb.html`)
- Kurs und Teil: n8n-Grundlagen · Überblick
- Quellenstand: Quell-Commit 7ba9359 (mit lokalen Änderungen in slides/kurs)
- Folien: Hauptteil 1 Titelfolie und 2 Inhaltsfolien; kein Q&A- oder Reserveteil

## Titelfolie

- Folien-ID: `title-slide`
- Titel: Cloud, Self-Hosted oder Managed?
- Untertitel: n8n-Grundlagen · Überblick

## 1. Die Betriebsformen unterscheiden sich darin, wer die Technik betreibt

- Folien-ID: `drei-wege`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/betrieb/drei-wege.html` (aus `grafiken.py`)
- Kernaussage: Die Software ist dieselbe. Der Unterschied liegt darin, wer die Technik betreibt.
- Sichtbare Inhalte: Drei Betriebsformen. Cloud: n8n betreibt die Instanz. Managed Hosting: ein Anbieter betreibt die eigene Instanz. Self-Hosted: das eigene Team kümmert sich um Updates, Backups, Zertifikate und Monitoring. Die Workflows baut in jedem Fall das eigene Team.
- Klickschritte:
  - Ausgangsbild: drei Betriebsformen, unten in allen dreien „Workflows baut Ihr Team“.
  - Klick 1: Cloud, n8n betreibt die Instanz, Start in Minuten, keine Wartung; der Kurs nutzt die kostenlose Testphase.
  - Klick 2: Managed Hosting, ein Anbieter betreibt die eigene Instanz ohne eigene Server-Pflege; Self-Hosted, das eigene Team kümmert sich um Updates, Backups, Zertifikate und Monitoring, dafür ohne Lizenzkosten.
  - Klick 3: Kernaussage.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Betriebsformen, unten in allen dreien „Workflows baut Ihr Team“. Klick 1: Cloud, n8n betreibt die Instanz, Start in Minuten, keine Wartung; der Kurs nutzt die kostenlose Testphase. Klick 2: Managed Hosting, ein Anbieter betreibt die eigene Instanz ohne eigene Server-Pflege; Self-Hosted, das eigene Team kümmert sich um Updates, Backups, Zertifikate und Monitoring, dafür ohne Lizenzkosten. Klick 3: Kernaussage. Überleitung: drei Leitfragen für die Wahl.
- Übergang: drei Leitfragen für die Wahl.

## 2. Volumen, Datensouveränität und IT-Kapazität entscheiden die Wahl

- Folien-ID: `leitfragen`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/betrieb/leitfragen.html` (aus `grafiken.py`)
- Kernaussage: Erst die drei Fragen klären, dann die Betriebsform wählen. Ein späterer Umzug bleibt möglich.
- Sichtbare Inhalte: Drei Leitfragen: Volumen, Datensouveränität und IT-Kapazität. In der Cloud steigen die Kosten mit den Executions. EU-Rechenzentren erleichtern die DSGVO. Ohne IT-Kapazität passen Cloud oder Managed Hosting.
- Klickschritte:
  - Ausgangsbild: drei Leitfragen ohne Antworten.
  - Klick 1: Volumen, in der Cloud steigen die Kosten mit den Executions, bei eigener Instanz bleiben die Server-Kosten gleich.
  - Klick 2: Datensouveränität, in regulierten Branchen ist zu klären, wo Daten verarbeitet werden dürfen; EU-Rechenzentren erleichtern die DSGVO.
  - Klick 3: IT-Kapazität, ohne IT passen Cloud oder Managed Hosting, eine ungepflegte Self-Host-Instanz wird zum Sicherheitsrisiko; Kernaussage, ein späterer Umzug bleibt möglich.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Leitfragen ohne Antworten. Klick 1: Volumen, in der Cloud steigen die Kosten mit den Executions, bei eigener Instanz bleiben die Server-Kosten gleich. Klick 2: Datensouveränität, in regulierten Branchen ist zu klären, wo Daten verarbeitet werden dürfen; EU-Rechenzentren erleichtern die DSGVO. Klick 3: IT-Kapazität, ohne IT passen Cloud oder Managed Hosting, eine ungepflegte Self-Host-Instanz wird zum Sicherheitsrisiko; Kernaussage, ein späterer Umzug bleibt möglich. Überleitung: Zurück in die Lektion, dort werden Fälle zugeordnet.
- Übergang: Zurück in die Lektion, dort werden Fälle zugeordnet.
