# Kurzer Starter fuer den Wasserkocher-Benchmark.
# Aufruf im Terminal (kurze Zeile, kein PSReadLine-Wrapping-Problem):
#   .\run-benchmark.ps1
# Optional mit eigenen Argumenten, z. B.:
#   .\run-benchmark.ps1 --bericht ergebnis.json
Set-Location $PSScriptRoot
& python benchmark.py --model qwen3:4b @args
