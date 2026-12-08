# Durchsprechfassung: Credentials sicher vorbereiten

- Deck: `slides/kurs/zugangsdaten.qmd` (gerendert `slides/kurs/zugangsdaten.html`)
- Kurs und Teil: n8n-Grundlagen · Erste Workflows
- Quellenstand: Quell-Commit 7ba9359 (mit lokalen Änderungen in slides/kurs)
- Folien: Hauptteil 1 Titelfolie und 2 Inhaltsfolien; kein Q&A- oder Reserveteil

## Titelfolie

- Folien-ID: `title-slide`
- Titel: Credentials sicher vorbereiten
- Untertitel: n8n-Grundlagen · Erste Workflows

## 1. Credentials liegen getrennt vom Workflow und lassen sich widerrufen

- Folien-ID: `arten`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/zugangsdaten/arten.html` (aus `grafiken.py`)
- Kernaussage: Credentials liegen getrennt vom Workflow, sind mehrfach nutzbar und lassen sich widerrufen.
- Sichtbare Inhalte: Drei Knoten eines Workflows greifen auf getrennt gespeicherte Credentials zu: das Postfach mit einem App-Passwort, der Mailversand mit OAuth und Gemini mit einem API-Schlüssel.
- Klickschritte:
  - Ausgangsbild: drei Knoten, Postfach lesen, Mail senden, Text mit Gemini.
  - Klick 1: Jeder Knoten muss sich beim Dienst ausweisen; n8n speichert die Zugangsdaten als Credential getrennt vom Workflow, mehrfach nutzbar und geschützt.
  - Klick 2: drei Arten, App-Passwort für das Postfach, OAuth mit Anmeldung beim Anbieter und begrenztem Zugriff, API-Schlüssel für Gemini aus AI Studio.
  - Klick 3: Kernaussage. Für den ersten Durchlauf reicht eine simulierte Mail, echte Konten folgen später.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Knoten, Postfach lesen, Mail senden, Text mit Gemini. Klick 1: Jeder Knoten muss sich beim Dienst ausweisen; n8n speichert die Zugangsdaten als Credential getrennt vom Workflow, mehrfach nutzbar und geschützt. Klick 2: drei Arten, App-Passwort für das Postfach, OAuth mit Anmeldung beim Anbieter und begrenztem Zugriff, API-Schlüssel für Gemini aus AI Studio. Klick 3: Kernaussage. Für den ersten Durchlauf reicht eine simulierte Mail, echte Konten folgen später. Überleitung: drei Regeln.
- Übergang: drei Regeln.

## 2. Drei Regeln machen Credentials sicher

- Folien-ID: `regeln`
- Quellpfade: `slides/kurs/decks.py`, `slides/kurs/includes/zugangsdaten/regeln.html` (aus `grafiken.py`)
- Kernaussage: Credentials wie echte Schlüssel behandeln: begrenzen, dokumentieren, bei Verdacht widerrufen.
- Sichtbare Inhalte: Drei Regeln: kein Hauptpasswort im Workflow, so wenig Rechte wie möglich, Test und Produktion trennen.
- Klickschritte:
  - Ausgangsbild: leer.
  - Klick 1: Kein Hauptpasswort im Workflow.
  - Klick 2: So wenig Rechte wie möglich, ein Credential bekommt nur, was der Workflow braucht.
  - Klick 3: Test und Produktion trennen; dazu der Grundsatz, eine kompromittierte Instanz kann Mail, CRM und Datenbanken öffnen, und die Kernaussage.
- Sprechernotizen: Drei Klicks, etwa 2 Minuten. Ausgangsbild: leer. Klick 1: Kein Hauptpasswort im Workflow. Klick 2: So wenig Rechte wie möglich, ein Credential bekommt nur, was der Workflow braucht. Klick 3: Test und Produktion trennen; dazu der Grundsatz, eine kompromittierte Instanz kann Mail, CRM und Datenbanken öffnen, und die Kernaussage. Überleitung: Zurück in die Lektion, dort wird ein eigener Zugang geplant.
- Übergang: Zurück in die Lektion, dort wird ein eigener Zugang geplant.
