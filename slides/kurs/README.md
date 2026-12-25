# Kursdecks im Hausstil KI-Grundlagen

Ein Deck je Lektion der Plattform (kurse.kirenz.de, Kurs `n8n-grundlagen`). Die Decks sind
Grundlage für den Folien-Reiter und die Screencasts der Lektionen. Für diesen Ordner gilt der
Hausstil KI-Grundlagen (dunkle Bühne, Klickgrafiken, Notizen als Regie), nicht das ältere
Regelwerk in `slides/ALTPROFIL.md`.

| Deck | Lektion (Slug) |
|---|---|
| automatisieren | index |
| orchestrierung | overview-what-is-n8n |
| bausteine | introduction |
| abrechnung | overview-pricing |
| betrieb | overview-hosting |
| zugangsdaten | first-workflows-credentials |
| erster-workflow | first-workflows-first-workflow |

Bauen:

1. Grafiken erzeugen: `python3 grafiken.py`
2. Decks erzeugen: `python3 decks.py`
3. Rendern: `for d in automatisieren orchestrierung bausteine abrechnung betrieb zugangsdaten erster-workflow; do quarto render $d.qmd; done`
4. Gerenderte HTML-Dateien committen und nach `kirenz/lernplattform`,
   `apps/web/public/slides/n8n-grundlagen/` kopieren. Von dort zeigt die Plattform sie im
   Folien-Reiter, und die Screencasts werden daraus aufgenommen.

Die Sprechertexte der Screencasts stehen in `kirenz/lernplattform`,
`docs/handoffs/n8n-grundlagen/screencasts/`. Preise stehen bewusst nicht auf den Folien.
Die Durchsprechfassung entsteht mit `python3 durchsprechfassung.py`.
