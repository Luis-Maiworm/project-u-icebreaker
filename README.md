# Project U Coding Challenge

Anbei ne kleine Python Aufgabe. Ganz gut um Test Driven Development und Python näher kennenzulernen. 
Nutzt gern Google und schaut euch Syntax etc an. Verzichtet gerne auf KI - da wärt ihr in 10 Sekunden durch und es wär halt langweilig. 

## Setup

### macOS / Linux

```bash
git clone https://github.com/Luis-Maiworm/project-u-coding-challenge
cd project-u-coding-challenge
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows PowerShell

```powershell
git clone https://github.com/Luis-Maiworm/project-u-coding-challenge
cd project-u-coding-challenge
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Aufgabe

Implementiert die `build_pyramid(levels: int) -> str` in `to_implement.py` so, dass die Tests in `test_verify.py` bestehen.

Die Funktion soll:

- bei `levels = 0` einen leeren String zurückgeben
- für positive Werte eine zentrierte Pyramide mit `levels` Zeilen bauen
- bei negativen Werten `ValueError` werfen
- bei Nicht-`int`-Werten `TypeError` werfen

## Beispiele

`levels = 2`

```text
 *
***
```

`levels = 4`

```text
   *
  ***
 *****
*******
```

`levels = 5`

```text
	*
   ***
  *****
 *******
*********
```

## Testen

Die Tests laufen mit:

```bash
python -m pytest -q
```

Um direkt zu sehen, wie die Ausgabe aussieht, kannst du das Modul auch direkt starten:

```bash
python .\to_implement.py
```
