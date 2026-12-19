# Övning 2: MD5 HashCracker med Hashcat

#Lösenordpolicy
**Längd** 11 siffror (0-9)
**Mask för Hashcat:** `?d?d?d?d?d?d?d?d?d?d?d`
**Slumpgenerator:** `secret`

## Filer i repot

|Filnamn | Beskrivning |
|:--- | :--- |
| `safe-hash-py` | Python-skript som genererar 10 kryptografiskt säkra 11-siffriga lösenord. Rensad utskrift som endast visar MD5-hasar |
| `crack-hash.sh` | Bash-skript som visar de knäckta lösenorden.
| `pwned.png` | Skärmpdump från partner som bekräftar att alla 10 lösenord knäcktes |
| `README.md` | Dokumentationen med lösenordspolicy och instruktioner |


## Crack Challenge

Utmaningen genomförd! Samtliga 10 lösenord kunde knäckas med Hashcat.

Resultat: 10/10 (100 %).

Testat av Sandra – 2026-12-19

![Pwned](pwned.png)
