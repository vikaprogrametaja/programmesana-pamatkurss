speletaja_vards = str(input("kā tevi sauc?: ")) #ar šo es ievadu pirmo mainīgo. šim nav skaitliska vērtība. vnk spēlētāja vārds
jautajums2 = int(input("cik bieži dodies uz treniņiem nedēļā?: ")) #otrs mainīgais, bet šim ir skaitliska vērtība un tā būs viena no vērtībām ar kuru reiķināšu
jautajums3 = int(input("cik daudz min pavadi ceļā uz treniņu?: ")) #trešais mainīgais, šim ir skaitliska vērtība un šo reizinās ar otro mainīgo
rezultats = (jautajums2 * jautajums3) /60 #otrā un treša manīgā apreiķināšana
print(speletaja_vards, "iznākums ir:", rezultats, "stundas") #izprintēta atbilde
