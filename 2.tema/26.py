"""
Spēle "Suņu kari"
veidotāja; Viktorija Helēna Bunte 11.a 
datums: 02.12.2026
"""
vards = input("Ievadi suņa šķirni: ")

speks = int(input("Suņa uzbrukums: "))

veiksme = float(input("Neuzbrukšanas iespējamība: "))

rezultats = ((speks ** 3) * veiksme // speks) #šī formula apreiķina visu dotos liemumus un iedot rezultātu kāpinot un dalot, dalījumu noapaļojot kā veselu sk. 

print(f"{vards} duelī uzbruks ar {rezultats:.1f} spēku!")