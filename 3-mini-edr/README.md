# Övning 3 - AV/EDR Malware test i Windows-miljö

## Beskrivning
Simulerar ett malware-hot med hjälp av EICAR i Python för att utvärdera och testa att systemets AV/EDR skydd reagerar på hot och loggar händelser korrekt.

## Körning 

**Python-skript (`av-test.py`):**
Körs i PowerShell med kommandot `python av-test.py`. Skriptet anger vilket OS som körs och i detta fall Windows, räknar ut SHA-256-hashen, genererar en länk till VirusTotal samt skapar testfilen `AV-TEST-NOT-DANGEROUS.txt`

```bash
python av-test.py
```


**PowerShell-skript (`get-telemetry.ps1`):**
Körs med kommandot `.\get-telemetry.ps1`. Använder `Get-WinEvent` för att söka i `Windows Defender` för att ta fram detektion och vilka åtgärder som gjorts.

```bash
.\get-telemetry.ps1
```
## Detektion
Windows Defender upptäckte testfilen och loggade den i Event ID 1116 `Virus:DOS/EICAR_Test_File` och la den i karantän under Event ID 1117.

Filens SHA-256-hash är: `275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f` och den har på VirusTotal flaggats som ett testhot på de flesta säkerhetsleverantörerna.

## Skärmdump
![Skärmdump](dump.png)





