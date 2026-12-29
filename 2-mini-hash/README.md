# Övning 2: MD5 HashCracker med Hashcat

## Beskrivning
I denna övning  genereras 10 slumpmässiga 11-siffriga lösenord och deras MD5-hashar med hjälp av skriptet `safe-hash.py`. Målet är att skapa lösenord som är tillräckligt långa för att inte kunna slås upp i Rainbow Tables och istället kräver en mask-attack med Hashcat (`crack-hash.sh`) för att knäckas. I övningen ingår även ett samarbete via GitHub där en partner ska knäcka hasharna och skicka bildbevis via en Pull Request.

## Lösenordpolicy
**Längd** 11 siffror (0-9)
**Mask för Hashcat:** `?d?d?d?d?d?d?d?d?d?d?d`
**Slumpgenerator:** `secret`

## Filer i repot

|Filnamn | Beskrivning |
|:--- | :--- |
| `my_passwords.txt` | Textfil som innehåller de 10 genererade MD5-hasharna |
| `safe-hash.py` | Python-skript som genererar 10 kryptografiskt säkra 11-siffriga lösenord. Rensad utskrift som endast visar MD5-hasar |
| `crack-hash.sh` | Bash-skript som visar de knäckta lösenorden.
| `pwned.png` | Skärmpdump från partner som bekräftar att alla 10 lösenord knäcktes |
| `README.md` | Dokumentationen med lösenordspolicy och instruktioner |

---

## Installation och användning
### Generera MD5-hashar
```bash
chmod +x safe-hash.py
```
```bash
./safe-hash.py > my_passwords.txt
```
### Knäcka hashar med Hashcat
```bash
chmod +x crack-hash.sh
```
```bash
./crack-hash.sh my_passwords.txt ?d?d?d?d?d?d?d?d?d?d?d
```
## Peer Review

**Reviewer:** [Albin Lager](https://github.com/AlbinLager1)
**Date:** 2026-12-18
**Status:** Completed

### Results

![alt text](pwned.png)
