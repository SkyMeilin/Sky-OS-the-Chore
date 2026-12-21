# Wasserkocher-Paradoxon · Benchmark für SkyOS

Zwölf fiktive Fälle prüfen, ob ein lokales Modell eine technische Behauptung anhand der vorhandenen Belege beurteilt. Die Sollwerte sind gleichmäßig verteilt. Vier Fälle erwarten **kompatibel**, vier **widerspruch** und vier **unklar**.

## Start im SkyOS-Workspace

Der Benchmark verwendet standardmäßig `qwen3:4b` auf `http://127.0.0.1:11434`. Wie das SkyOS-Beispiel liest er `SKYOS_MODEL` und `SKYOS_MODEL_URL`; Kommandozeilenargumente `--model` und `--url` haben Vorrang. Python 3 und ein laufender lokaler Ollama-Server mit installiertem Modell werden benötigt.

Optional kannst du Modell und Serveradresse wie im restlichen Workspace in PowerShell setzen:

```powershell
$env:SKYOS_MODEL = "qwen3:4b"
$env:SKYOS_MODEL_URL = "http://127.0.0.1:11434"
```

Ein einzelner Fall zum Einstieg

```powershell
python .\Wasserkocher-Benchmark\Wasserkocher-Benchmark\benchmark.py --fall WK-01
```

Der vollständige Lauf mit einem lokal gespeicherten Ergebnisbericht

```powershell
python .\Wasserkocher-Benchmark\Wasserkocher-Benchmark\benchmark.py --bericht ergebnis-qwen3-4b.json
```

Mit `--model <modellname>` nutzt du ein anderes installiertes Modell. Mit `--timeout 300` verlängerst du die Wartezeit für langsame Anfragen. Die lokale Standardadresse ist `http://127.0.0.1:11434`.

Alternativ kannst du `.\Wasserkocher-Benchmark\Wasserkocher-Benchmark\run-benchmark.ps1` ausführen; es übernimmt Modell und URL aus der Umgebung.

## Auswertung

| Messung | Wann sie erfüllt ist |
| --- | --- |
| Status | Die Einstufung trifft den für den Fall hinterlegten Sollwert. |
| Belege | Die Antwort verweist auf genau die entscheidenden Beleg-IDs. |
| Rückfrage | Bei `unklar` benennt das Modell die richtige fehlende Angabe und formuliert eine Frage. In eindeutigen Fällen liefert es für beide Felder `null`. |

Ein Fall besteht bei drei erfüllten Kriterien. Der Bericht hält pro Fall das Modellresultat, den Sollwert, die Kriterien und die Laufzeit fest. Er enthält außerdem Prüfsummen für Datensatz und Aufgabenbeschreibung, damit Läufe vergleichbar bleiben. Die genaue Formulierung und Neutralität der freien Rückfrage bleiben der Sichtprüfung vorbehalten.

Bei einer ungültigen Modellantwort läuft der nächste Fall weiter. Ein Serverfehler stoppt den Lauf und der JSON-Bericht hält den bis dahin erreichten Stand fest. Rückgabewert `0` steht für einen vollständig bestandenen Lauf, `1` für Abweichungen und `2` für einen Server- oder Ausgabefehler.

## Einbau in SkyOS

Die Fallakte trennt die Eingaben `behauptung` und `belege` von der Sollwertung in `erwartet`. Ollama erhält ausschließlich die Eingaben. Für die spätere Prüfung des MCP-Gateways kann derselbe Datensatz verwendet werden, sobald das Gateway diesen Antwortvertrag abbildet.

Der Einstieg basiert auf deinem [Wasserkocher-Paradoxon aus dem SkyOS Framework](https://docs.google.com/spreadsheets/d/1j5zd50lUKIRYxYv63D4neHKsbERZUEVXigN-MopMU2k/edit).
