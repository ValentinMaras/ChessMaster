# Schachtraining

Schach lernen und trainieren, als installierbare Web-App. Läuft offline, ohne Konto und ohne Tracking.

- **Heute:** Tagestraining aus fälligen Fehlern, einer Lektion und fünf neuen Aufgaben
- **Kurs:** 50 geführte Lektionen in zehn Kapiteln, von den Grundlagen bis zu berühmten Mattbildern
- **Taktik:** 817 Aufgaben, Schwierigkeit passt sich an, Fehler kommen wieder
- **Endspiele:** 11 Stellungen gegen den Computer
- **Partie:** sieben Spielstufen, auf Wunsch mit Trainer, der vor groben Fehlern warnt, danach Auswertung der größten Fehler

Der Stand liegt nur im Browser (localStorage-Schlüssel `schach`, nicht umbenennen). Übertragen: Heute, Verlauf und Trefferquote, Stand übertragen.

## Aufbau

| Datei | Inhalt |
| --- | --- |
| `index.html` | gesamte Oberfläche |
| `engine.js` | Schachregeln und Computergegner, läuft auch als Worker |
| `kurs.json` | Lektionen, erzeugt mit `werkzeuge/kurs.py` |
| `puzzles.json` | Aufgaben, aus Computerpartien erzeugt und mit Stockfish geprüft |
| `holz/` | Holzbilder für Hintergrund und Felder, selbst erzeugt |
| `sw.js` | Offline-Speicher |

Neue Version: Nummer in `index.html` und `VERSION` in `sw.js` hochzählen.

Die Werkzeuge brauchen Python mit `chess` und ein installiertes Stockfish und werden aus dem Hauptordner gestartet: `python3 werkzeuge/kurs.py`. Neue Aufgaben: `python3 werkzeuge/aufgaben_suchen.py 1 600`, danach `python3 werkzeuge/aufgaben_buendeln.py`.

Schrift: Jost, SIL Open Font License (`fonts/LICENSE-Jost.txt`).
