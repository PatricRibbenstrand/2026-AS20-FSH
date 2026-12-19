import platform
import hashlib
import time

print("Systemkontroll")
print()

system = platform.system()

if system == "Windows":
    # Fortsätt med Windows-specifik kod
    print("Windows upptäckt. Scriptet fortsätter..")

elif system == "Linux":
    print("Linux upptäckt. Detta script är avsett för Windows.")
    exit()

elif system == "Darwin":
    print("macOS upptäckt. Detta script är avsett för Windows.")
    exit()

else:
    print(f"Okänt operativsystem ({system}). Detta script är avsett för Windows. Avbryter körning.")
    exit()

print("=" * 60)

print("Hash/VirusTotal")
print()

# Använd raw string (r"...") så att \P bevaras exakt byte för byte
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

# Beräkna SHA-256 IOC och skriv ut en klickbar länk till VirusTotal
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()

print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")
print("=" *60)

print("Skapar testfil")
print()

#Skriv EICAR-signaturen till en fil
filnamn = r"C:\Users\Ribbe\\Desktop\AV-TEST-NOT-DANGEROUS.txt"
with open (filnamn, "w") as f:
	f.write(eicar_str)
print(f"[*] Skrev EICAR-testfil till: {filnamn}")

print("=" * 60)

time.sleep(15)

print("AV/EDR kontroll")
print()

try:
	with open(filnamn, "r") as f:
		fil_innehåll = f.read()
		if fil_innehåll == eicar_str:
			print("[!!!] Filen är kvar och kunde läsas. AV har inte agerat.")
 
except Exception as e:
    print("[!!!] Filen kunde inte läsas!")
    print("[!!!] AV har tagit bort/karantänat filen.")
    print("[---] Din AV/EDR-lösning är helt fungerande och skyddar mot kända virus-signaturer.")




