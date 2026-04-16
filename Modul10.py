import time
import datetime

nu = datetime.datetime.now()

print("--- UPPGIFT 1 & 2: Datum och tid ---")
print("Standard:", nu)
print("Bara datum:", nu.date())
print("Bara tid:", nu.time())

print("\n--- UPPGIFT 6, 7 & 8: Formatering ---")
print("Engelska lång:", nu.strftime("%d %B %Y"))
print("Engelska kort:", nu.strftime("%d %b %Y"))
manader = ["", "Januari", "Februari", "Mars", "April", "Maj", "Juni", "Juli", "Augusti", "September", "Oktober", "November", "December"]
print(f"Svenska: {nu.day} {manader[nu.month]} {nu.year}")

print("\n--- UPPGIFT 9: Dagar mellan datum ---")
datum_text = input("Skriv ett datum i framtiden (ÅÅÅÅ-MM-DD): ")
mal_datum = datetime.datetime.strptime(datum_text, "%Y-%m-%d")
print("Antal dagar emellan:", abs((mal_datum - nu).days))

print("\n--- UPPGIFT 4: Tidtagarur ---")
input("Tryck Enter för att starta...")
start = time.time()
input("Tryck Enter för att stoppa...")
print("Förfluten tid:", round(time.time() - start, 2), "sekunder")

print("\n--- UPPGIFT 10: Timer ---")
sekunder = int(input("Hur många sekunders timer vill du ha? "))
for i in range(sekunder, 0, -1):
    print(i)
    time.sleep(1)
print("DING DING! Tiden är ute!")

print("\n--- UPPGIFT 5: Spel med klocka ---")
handling = input("Vad vill du göra i spelet? ")
print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Du valde att: {handling}")

print("\n--- UPPGIFT 3: Uppdaterande klocka ---")
print("Visar klockan i 5 sekunder...")
for _ in range(5):
    print("\r" + datetime.datetime.now().strftime("%H:%M:%S"), end="")
    time.sleep(1)

print("\n\nProgrammet är klart!")