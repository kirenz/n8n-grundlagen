# Quelle der Kursdecks im Hausstil KI-Grundlagen (ein Deck je Lektion, Grundlage für die Screencasts).
# Nach Änderungen: python3 grafiken.py && python3 decks.py, dann quarto render <deck>.qmd
# Inhalte folgen den Buchkapiteln und Units der Lektionen; Preise stehen bewusst nicht auf den Folien.
exec(open('_bau.py').read())

deck('automatisieren', 'Was sich automatisieren lässt', 'Einstieg', [
('merkmale', 'Ein fester Workflow übernimmt Schritte mit drei Merkmalen', 'automatisieren/merkmale.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: das Montagsbeispiel aus dem Kundenservice, 23 Mails, je Mail drei Schritte, rechts die drei Merkmale. Klick 1: Bestätigen und Eintragen erfüllen alle drei Merkmale, ein fester Workflow kann sie übernehmen. Klick 2: Die inhaltliche Antwort fällt zwar regelmäßig an und läuft über digitale Systeme, ist aber nicht regelbasiert, weil jede Antwort ein Urteil im Einzelfall braucht. Klick 3: Kernaussage. Geprüft wird jeder Schritt einzeln. Überleitung: Was passiert mit Schritten ohne feste Regel?'),
('mittel', 'Fehlt die feste Regel, übernimmt ein anderes Mittel', 'automatisieren/mittel.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: die feste Regel mit Bestätigen und Eintragen. Klick 1: KI-Schritt, ein Sprachmodell erkennt eine Beschwerde und schreibt einen Antwortentwurf; der Ablauf drumherum bleibt fest. Die Linie unten reicht von fest bis Urteil im Einzelfall. Klick 2: Ein Agent wählt seinen Weg je Fall, prüft Bestellstatus und Kulanzrichtlinie und macht einen Vorschlag; ein Mensch gibt ihn frei, weil das Ermessen Folgen hat. Klick 3: Kernaussage. Überleitung: Zurück in die Lektion, dort folgt die eigene Schrittliste.'),
])

deck('orchestrierung', 'Was n8n im Kern leistet', 'Überblick', [
('schicht', 'n8n verbindet vorhandene Werkzeuge zu einem laufenden Ablauf', 'orchestrierung/schicht.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: Formular, Postfach und Tabelle als getrennte Werkzeuge. Klick 1: Darunter liegt n8n als Schicht mit drei Schritten, Eingang erkennen, Bestätigung senden, Zeile schreiben; jeder Schritt spricht mit einem Werkzeug. Die Schritte werden im visuellen Editor zusammengeklickt, eigener Code ist möglich, aber nicht nötig. Klick 2: Ein KI-Modell wird als externer Dienst angebunden, n8n ist selbst kein Modell, auch kein Code-Editor und kein Data Warehouse. Klick 3: Kernaussage. Überleitung: Was sich für das Team ändert.'),
('vorher-nachher', 'Mit n8n läuft jede Nachricht gleich, die Antwort bleibt beim Team', 'orchestrierung/vorher-nachher.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Zeilen, Eingang bemerken, bestätigen und eintragen, Ergebnis. Klick 1: Von Hand schaut jemand irgendwann ins Postfach, tippt und überträgt; das Ergebnis hängt von der Tagesform ab. Klick 2: Mit n8n erkennt der Trigger jede Nachricht sofort, beide Schritte laufen automatisch, jede Nachricht wird gleich behandelt. Klick 3: Kernaussage. Überleitung: Zurück in die Lektion, dort folgt die Einordnung eigener Vorhaben.'),
])

deck('bausteine', 'Die vier Bausteine', 'Überblick', [
('trigger-workflow', 'Der Trigger startet die Kette, der Workflow ist die ganze Kette', 'bausteine/trigger-workflow.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: die Kette vom Kontaktformular, vier Schritte. Klick 1: Der erste Schritt ist der Trigger, er startet die Kette ohne Zutun. Trigger gibt es zeitgesteuert, app-spezifisch oder manuell zum Testen. Klick 2: Die Klammer um alle Schritte ist der Workflow. Klick 3: Kernaussage. Ein gespeicherter Workflow startet nicht von selbst, er braucht einen Trigger. Überleitung: das zweite Paar, Node und Execution.'),
('node-execution', 'Eine Node ist ein Schritt, eine Execution ein ganzer Durchlauf', 'bausteine/node-execution.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: dieselbe Kette. Klick 1: Ein einzelner Schritt ist eine Node, deutsch auch Knoten. Sie nimmt Daten vom vorigen Schritt an, führt eine Aktion aus und reicht das Ergebnis weiter. Klick 2: Jeder vollständige Durchlauf ist eine Execution und steht als eigene Zeile in der Liste, mit Status; der dritte Durchlauf zeigt einen Fehler in einem Schritt. Klick 3: Kernaussage. n8n protokolliert je Execution Eingangsdaten, Ergebnisse jeder Node und Fehler. Überleitung: Zurück in die Lektion, dort werden die vier Begriffe an neuen Beispielen geübt.'),
])

deck('abrechnung', 'Pro Execution statt pro Task', 'Überblick', [
('task-execution', 'Zapier und Make zählen Schritte, n8n zählt Durchläufe', 'abrechnung/task-execution.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: ein Durchlauf eines Workflows mit 50 Schritten. Klick 1: Klassische Anbieter wie Zapier und Make rechnen pro Task ab, jeder ausgeführte Schritt zählt, also 50 Einheiten für diesen einen Durchlauf. Klick 2: n8n rechnet pro Execution ab, der ganze Durchlauf zählt einmal. Klick 3: Kernaussage, die Abrechnungslogik formt das Design. Preise ändern sich regelmäßig und stehen deshalb nicht auf der Folie; die Lektion nennt die Größenordnung. Überleitung: worauf die Wahl außerdem ankommt.'),
('wahl', 'Neben der Abrechnung zählen Betrieb, KI-Knoten und Gesamtaufwand', 'abrechnung/wahl.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: Lizenzkosten als sichtbarster Posten. Klick 1: Betrieb, selbst betreiben lässt sich nur n8n, Zapier und Make laufen ausschließlich in der Cloud. Klick 2: KI-Knoten sind bei n8n Standard und bei klassischen Anbietern oft zugekauft, dort ist die Lernkurve flacher. Klick 3: Gesamtaufwand aus Einarbeitung, Pflege und Umzug, mit Kernaussage. Überleitung: Zurück in die Lektion, dort wird gerechnet.'),
])

deck('betrieb', 'Cloud, Self-Hosted oder Managed?', 'Überblick', [
('drei-wege', 'Die Betriebsformen unterscheiden sich darin, wer die Technik betreibt', 'betrieb/drei-wege.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Betriebsformen, unten in allen dreien „Workflows baut Ihr Team“. Klick 1: Cloud, n8n betreibt die Instanz, Start in Minuten, keine Wartung; der Kurs nutzt die kostenlose Testphase. Klick 2: Managed Hosting, ein Anbieter betreibt die eigene Instanz ohne eigene Server-Pflege; Self-Hosted, das eigene Team kümmert sich um Updates, Backups, Zertifikate und Monitoring, dafür ohne Lizenzkosten. Klick 3: Kernaussage. Überleitung: drei Leitfragen für die Wahl.'),
('leitfragen', 'Volumen, Datensouveränität und IT-Kapazität entscheiden die Wahl', 'betrieb/leitfragen.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Leitfragen ohne Antworten. Klick 1: Volumen, in der Cloud steigen die Kosten mit den Executions, bei eigener Instanz bleiben die Server-Kosten gleich. Klick 2: Datensouveränität, in regulierten Branchen ist zu klären, wo Daten verarbeitet werden dürfen; EU-Rechenzentren erleichtern die DSGVO. Klick 3: IT-Kapazität, ohne IT passen Cloud oder Managed Hosting, eine ungepflegte Self-Host-Instanz wird zum Sicherheitsrisiko; Kernaussage, ein späterer Umzug bleibt möglich. Überleitung: Zurück in die Lektion, dort werden Fälle zugeordnet.'),
])

deck('zugangsdaten', 'Credentials sicher vorbereiten', 'Erste Workflows', [
('arten', 'Credentials liegen getrennt vom Workflow und lassen sich widerrufen', 'zugangsdaten/arten.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: drei Knoten, Postfach lesen, Mail senden, Text mit Gemini. Klick 1: Jeder Knoten muss sich beim Dienst ausweisen; n8n speichert die Zugangsdaten als Credential getrennt vom Workflow, mehrfach nutzbar und geschützt. Klick 2: drei Arten, App-Passwort für das Postfach, OAuth mit Anmeldung beim Anbieter und begrenztem Zugriff, API-Schlüssel für Gemini aus AI Studio. Klick 3: Kernaussage. Für den ersten Durchlauf reicht eine simulierte Mail, echte Konten folgen später. Überleitung: drei Regeln.'),
('regeln', 'Drei Regeln machen Credentials sicher', 'zugangsdaten/regeln.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: leer. Klick 1: Kein Hauptpasswort im Workflow. Klick 2: So wenig Rechte wie möglich, ein Credential bekommt nur, was der Workflow braucht. Klick 3: Test und Produktion trennen; dazu der Grundsatz, eine kompromittierte Instanz kann Mail, CRM und Datenbanken öffnen, und die Kernaussage. Überleitung: Zurück in die Lektion, dort wird ein eigener Zugang geplant.'),
])

deck('erster-workflow', 'Der erste Workflow', 'Erste Workflows', [
('stationen', 'Ein Item wandert durch fünf Stationen', 'erster-workflow/stationen.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: die fünf Stationen in der Reihenfolge des Datenflusses, der manuelle Trigger lavender. Klick 1: Receive email erzeugt ein Item, einen Datensatz mit vier Feldern: sender, subject, text, received_at. Klick 2: Send confirmation trägt bei To Email den Ausdruck {{ $json.sender }} ein; $json liest aus dem direkt vorigen Knoten. Klick 3: Kernaussage. Ausdrücke stehen in doppelten geschweiften Klammern und werden beim Lauf ausgewertet. Überleitung: Was passiert, wenn ein Knoten dazwischen liegt?'),
('knotenname', 'Liegt ein Knoten dazwischen, braucht der Ausdruck den Knotennamen', 'erster-workflow/knotenname.html',
 'Drei Klicks, etwa 2 Minuten. Ausgangsbild: dieselben Stationen, Prepare table entry braucht den Absender. Klick 1: {{ $json.sender }} liest hier aus Send confirmation, dort gibt es kein Feld sender, die Spalte bleibt leer. Klick 2: Der Ausdruck mit Knotennamen $(\'Receive email\').item.json.sender liest gezielt aus Receive email. Klick 3: Kernaussage; heißt der Knoten noch Edit Fields, findet der Ausdruck nichts, deshalb jeden Knoten sofort umbenennen. Überleitung: Zurück in die Lektion, dort wird der Workflow Schritt für Schritt gebaut.'),
])
