"""
Spēle "Suņu kari"
veidotāja; Viktorija Helēna Bunte 11.a 
datums: 02.12.2026
"""
vards = input("Ievadi suņa šķirni: ")
speks = int(input("Suņa uzbrukums: "))
veiksme = float(input("Neuzbrukšanas iespējamība: "))
rezultats = ((speks ** 3) * veiksme // speks)

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")