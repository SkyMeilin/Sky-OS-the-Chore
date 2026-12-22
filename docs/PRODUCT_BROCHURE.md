# Sky OS – Das Framework

**Agency Level Up**  
agencylevelup2025@gmail.com  
[Gravatar](https://gravatar.com/skymeilin) · [WordPress](https://skymeilin.wordpress.com/)

**Produktbroschüre · 22. Dezember 2026**

## Deine KI-Infrastruktur. Modular, lokal kontrollierbar und erweiterbar.

SkyOS ist ein codebasiertes Framework für den Aufbau eigener KI-gestützter Arbeitsabläufe. Es verbindet eine plattformübergreifende Oberfläche mit Python-Diensten, Docker-Infrastruktur und Werkzeugen über das Model Context Protocol (MCP).

Statt Geschäftsprozesse in voneinander getrennten Automatisierungen zu verteilen, schafft SkyOS eine gemeinsame technische Grundlage: nachvollziehbare Komponenten, klar abgegrenzte Zuständigkeiten und kontrollierte Schnittstellen.

## Eine gemeinsame Oberfläche für mehrere Geräte

Die SkyOS-App basiert auf Compose Multiplatform. Das Projekt enthält gemeinsame UI-Quellen und vorbereitete Ziele für Android, Desktop und Web. Die Oberfläche zeigt den Framework-Status und die 15 Agency-Departments mit ihren Team-Leadern, Best Practices und MCP/CIP-Kontexten.

Die Department-Ansicht unterstützt Suche und Detailanzeige. Dadurch wird aus der Organisationsstruktur eine nutzbare Übersicht für Teams und Arbeitsbereiche.

## Infrastruktur, die sich prüfen lässt

SkyOS verbindet mehrere Bausteine:

- **Python** für Dienste und Integrationen.
- **Docker Compose** für reproduzierbare lokale Services.
- **PostgreSQL** für strukturierte, dauerhafte Daten.
- **MCP** für klar definierte Werkzeuge und kontrollierte Aufrufe.
- **Hugging Face Hub** für ausgewählte Modellmetadaten.

Der lokale PostgreSQL-Dienst ist eingerichtet und wurde über den MCP-Statusaufruf erfolgreich erreicht. Hugging-Face-Metadaten werden erst nach ausdrücklicher Freigabe abgefragt. Zugangsdaten gehören in die lokale `.env` und nicht in den Quellcode.

## Kontrollierte Entwicklungswerkzeuge

Der SkyOS-MCP-Server bietet lokale Funktionen für Workspace-Status, Dateisuche und -lesen sowie Git-Informationen. Build- und Testaktionen sind auf festgelegte Ziele begrenzt und verlangen eine ausdrückliche Bestätigung. Safepoint-Änderungen werden separat und nachvollziehbar angehängt.

So bleiben Prüfungen und Änderungen sichtbar, statt als nicht nachvollziehbare Hintergrundaktion zu laufen.

## Für Agenturen, die eigene Abläufe aufbauen

SkyOS richtet sich an Teams, die KI-Funktionen mit ihren bestehenden Prozessen verbinden möchten – etwa Wissenszugriff, interne Werkzeuge, Content-Arbeit oder Lead-Abläufe. Die 15 Departments von Agency Level Up beschreiben dafür Rollen, Best Practices und geplante Context-Protocol- sowie CIP-Anbindungen.

## Technischer Stand

SkyOS wird aktiv entwickelt. Die lokale PostgreSQL-Anbindung und die MCP-Werkzeuge sind verfügbar; die Python-Tests bestehen. Android-, Desktop- und Web-Ziele sind im Projekt vorbereitet. Externe Dienste wie Google-OAuth, WordPress-Publishing, Gerätezugriff und die gemeinsame Zusammenarbeit mit Dot sind noch nicht vollständig integriert oder verifiziert.

SkyOS ist damit eine erweiterbare technische Basis und kein fertig ausgerolltes Produktionssystem.

## SkyOS kennenlernen

**Agency Level Up**  
agencylevelup2025@gmail.com  
[gravatar.com/skymeilin](https://gravatar.com/skymeilin)  
[skymeilin.wordpress.com](https://skymeilin.wordpress.com/)
