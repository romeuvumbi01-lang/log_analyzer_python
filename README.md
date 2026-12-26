# Log Analyzer Python

Python security log analyzer that detects brute-force login attacks, ranks attackers by IP and user, and generates a threat report.

## What it does
- Parses authentication logs and extracts user and IP
- Counts failed login attempts per user and per IP
- Ranks attackers from most to least dangerous
- Flags suspects above a threshold
- Lists clean users who were never attacked
- Handles missing files without crashing

## How to run
python analisador.py

## Example output
=== RELATORIO DE AMEACA ===
Ranking de usuarios atacados:
1 admin 7
2 root 3
3 ana 1
Suspeitos acima do limite 3 : ['admin', 'root']
Usuarios limpos: {'joao'}

## Built with
Python 3 - dictionaries, sorted with lambda, enumerate, sets, list comprehension, try/except
