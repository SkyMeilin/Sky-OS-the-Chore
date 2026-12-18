# SkyOS Workspace

Ein kleines Python-Projekt für einen lokalen Modellaufruf. Die Vorlage
ai_studio_code.py hat dafür einen Prompt an Gemini gesendet. Dieses Projekt
verwendet dasselbe Grundmuster mit einem lokalen Ollama-Server.

## In der IDE

Öffne Dateien im Explorer. Änderungen werden in diesem Browser gespeichert.
Mit „Importieren“ kannst du lokale Dateien oder einen Ordner aufnehmen.
„ZIP exportieren“ lädt eine Kopie des aktiven Projekts herunter.

## Das Python-Beispiel starten

Starte Ollama und setze SKYOS_MODEL auf einen installierten Modellnamen.
Optional setzt SKYOS_MODEL_URL die Basisadresse deines Servers.

```sh
python src/main.py "Wie schreibe ich einen Unit-Test in Python?"
python -m unittest discover -s tests
```

Das Python-Beispiel ist unabhängig von der Chat-Seitenleiste der IDE.
Konfiguriere die Verbindung für den Browser über das Zahnrad im Chat.
