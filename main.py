"""
main.py: čtvrtý projekt do Engeto Online Python Akademie

author: Klára Chvalinová
email: klarachvalinova@seznam.cz
"""

ukoly = []

def pridat_ukol():
    while True:
        nazev_ukolu = input("Zadejte název úkolu: ")
        popis_ukolu = input("Zadejte popis úkolu: ")
    
        if not nazev_ukolu or not popis_ukolu:
            print("Musí být zadaný název i popis úkolu. Zadejte oba dva údaje.")
        else:
            ukol = {
                "název": nazev_ukolu,
                "popis": popis_ukolu
            }
            ukoly.append(ukol)
            print(f"Úkol {nazev_ukolu} byl přidán.")
            break

def zobrazit_ukoly():
    if not ukoly:
        print("Seznam úkolů je prázdný.")
    else:
        for cislo_ukolu, ukol in enumerate(ukoly, start=1):
            print(f"{cislo_ukolu}. {ukol['název']} - {ukol['popis']}")

def odstranit_ukol():
    while True:
        if not ukoly:
            print("Nenalezeny žádné úkoly.")
            break

        zobrazit_ukoly()
        cislo_ukolu_ke_smazani = input("Zadejte číslo úkolu, který chcete odstranit: ")
        
        if not cislo_ukolu_ke_smazani.isnumeric():
            print("Můžete zadat pouze číslici.")
            continue
            
        cislo = int(cislo_ukolu_ke_smazani)
    
        if 1 <= cislo <= len(ukoly):
            index = cislo - 1
            ukoly.pop(index)
            print(f"Úkol {cislo}. byl odstraněn.")
            break
        else:
            print("Žádný úkol pod tímto číslem neexistuje.")

def hlavni_menu():
    while True:
        print("Správce úkolů - Hlavní menu",
          "1. Přidat nový úkol",
          "2. Zobrazit všechny úkoly",
          "3. Odstranit úkol",
          "4. Konec programu",
          sep="\n")
        cislo_funkce = input("Vyberte možnost (1-4):")
     
        if cislo_funkce == "1":
            pridat_ukol()
        elif cislo_funkce == "2":
            zobrazit_ukoly()
        elif cislo_funkce == "3":
            odstranit_ukol()
        elif cislo_funkce == "4":
            print("Konec programu.")
            break
        else:
            print("Zadejte číslo funkce, kterou chcete vykonat (1–4).")

if __name__ == "__main__":
    hlavni_menu()
