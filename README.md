# Briefing – Kuratierter Newsfeed

Automatisch generierter, kuratierter Newsfeed mit Bias-Einordnung, journalistischer Analyse und Folgefragen.

## Struktur

```
newsfeed-repo/
├── index.html          # Generierte Single-File-App (HTML/CSS/JS)
├── build_newsfeed.py   # Baut index.html neu (Artikel, Bilder, Modalinhalt)
├── add_questions.py    # Fügt Folgefragen-Accordion zu allen Artikeln hinzu
└── README.md
```

## Workflow

1. **Artikel anpassen:** `build_newsfeed.py` editieren → `python3 build_newsfeed.py`
2. **Folgefragen anpassen:** `add_questions.py` editieren → `python3 add_questions.py`
3. Ergebnis: `index.html` (vollständige App, kein Build-Tool nötig)

## Lokal starten

```bash
# Kein Server nötig — direkt im Browser öffnen:
open index.html

# Oder mit lokalem Server (empfohlen):
python3 -m http.server 8080
# → http://localhost:8080
```

## Features

- Themenblöcke: Geopolitik, Krieg & Konflikt, Schweiz, Wirtschaft, Märkte, Technologie, YouTube/Video
- Bias-Chip pro Artikel (Links bis Rechts, Satire)
- Modal mit: Zusammenfassung, 5 journalistische Kriterien, Bias-Analyse, Quellen-Links
- Folgefragen-Accordion (3 Fragen + Antworten pro Artikel)
- Dark/Light-Mode Toggle
- Responsive

## Deployment

Statische Single-File → funktioniert auf GitHub Pages, Netlify, Vercel, S3 etc.

### GitHub Pages
1. Repo erstellen
2. Alle Dateien ins Root pushen
3. Settings → Pages → Branch: main, Folder: / (root)
4. `index.html` wird automatisch als Einstiegspunkt erkannt

## Python-Abhängigkeiten

Keine externen Pakete — nur Python 3 Standard Library.
