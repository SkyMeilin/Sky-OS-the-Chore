- name: Cache Next.js build & dependencies
  uses: actions/cache@v5.1.0
  with:
    # Verzeichnisse / Muster zum Zwischenspeichern und Wiederherstellen
    path: |
      ~/.npm
      ${{ github.workspace }}/.next/cache
    # Eindeutiger Schlüssel (ändert sich bei geänderten Lockfiles oder Quellcode)
    key: ${{ runner.os }}-nextjs-${{ hashFiles('**/package-lock.json') }}-${{ hashFiles('**/*.js', '**/*.jsx', '**/*.ts', '**/*.tsx') }}
    # Fallback-Schlüssel, falls kein exakter Treffer gefunden wird (`cache-hit` ist dann false)
    restore-keys: |
      ${{ runner.os }}-nextjs-${{ hashFiles('**/package-lock.json') }}-
      ${{ runner.os }}-nextjs-
    # Optionale Parameter (bei Bedarf aktivieren oder anpassen):
    # upload-chunk-size: 33554432 # in Bytes (z. B. 32 MB)
    # enableCrossOsArchive: false
    # fail-on-cache-miss: false
    # lookup-only: false
    # save-always: false