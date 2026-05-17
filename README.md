# pegboard-py

Eine Lochplatte für Code-Quality-Tools in Python-Projekten.

Tools wie [Ruff](https://github.com/astral-sh/ruff) oder
[ty](https://github.com/astral-sh/ty) hängen wie an einer Lochplatte
griffbereit nebeneinander. `pegboard-py` lässt dich auswählen, welche
Tools über welche Dateien laufen sollen, ruft sie für dich auf und
sammelt die Ergebnisse an einem Ort.

## Status

Frühe Entwicklung. Dieses Projekt entsteht im Rahmen meiner persönlichen
Zeiteinteilung und ist noch nicht produktionsreif.

## Geplante Features

- Auswahl von Dateien und Ordnern aus einem Python-Projekt
- Mehrere Tools parallel mit verschiedenen Modi laufen lassen
- Asynchrone Ausführung mit Live-Status
- Konfigurierbare Tool-Pfade (System-PATH, Projekt-Venv, eigener Pfad)
- GUI auf Basis von PySide6

## Architektur

`pegboard-py` ist in zwei Schichten aufgeteilt:

- **Bibliothek** – die reine Python-Schicht, die Projekte einliest, Tools
  konfiguriert und ausführt. Kennt keine GUI.
- **GUI** – eine PySide6-Anwendung mit MVVM-Architektur, die die
  Bibliothek bedient.

## Tech-Stack

Python 3.12 · PySide6 · uv · pytest · ruff · ty

## Lizenz

MIT