import requests

# Společné nastavení pro POST požadavky (část 2 + bonus)
HEADERS = {"accept": "application/json","Content-Type": "application/json",}



# ČÁST 1: Vyhledání podle IČO

ico = input("Zadej IČO subjektu: ").strip()

url_ico = f"https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/{ico}"
response = requests.get(url_ico, timeout=10)

if response.status_code == 200:
    data = response.json()
    obchodni_jmeno = data["obchodniJmeno"]
    adresa = data["sidlo"]["textovaAdresa"]  
    print(obchodni_jmeno, adresa)
else:
    print("Subjekt nebyl nalezen (nebo nastala chyba při dotazu).")


print()  



# BONUS: 

url_ciselnik = "https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ciselniky-nazevniky/vyhledat"
data_ciselnik = {"kodCiselniku": "PravniForma", "zdrojCiselniku": "res"}

res_ciselnik = requests.post(url_ciselnik, headers=HEADERS, json=data_ciselnik, timeout=10)

polozky_ciselniku = []
if res_ciselnik.status_code == 200:
    ciselnik_data = res_ciselnik.json()
    
    ciselnik = ciselnik_data["ciselniky"][0]
    polozky_ciselniku = ciselnik["polozkyCiselniku"]


def findlegalform(hledany_kod, polozky):
    """Najde název právní formy podle kódu v číselníku. Když nenajde, vrátí 'Neznámá právní forma'."""
    for polozka in polozky:
        if polozka["kod"] == hledany_kod:
            nazev = polozka.get("nazev")

            
            if type(nazev) == list:
                # najít český název
                for jazykova_mutace in nazev:
                    if jazykova_mutace.get("kodJazyka") in ["cs", "cz", "CS", "CZ"]:
                        return jazykova_mutace.get("nazev")
                # když český ne, vezmu první
                if len(nazev) > 0:
                    return nazev[0].get("nazev")
            elif type(nazev) == str:
                return nazev

    return "Neznámá právní forma"



# ČÁST 2: Vyhledání podle názvu (POST)

hledany_nazev = input("Zadej název (nebo část názvu) subjektu: ").strip()

url_vyhledat = "https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/vyhledat"
data_vyhledat = {"obchodniJmeno": hledany_nazev}

res = requests.post(url_vyhledat, headers=HEADERS, json=data_vyhledat, timeout=10)

if res.status_code == 200:
    vysledek = res.json()
    pocet = vysledek["pocetCelkem"]
    print(f"Nalezeno subjektů: {pocet}")

    subjekty = vysledek["ekonomickeSubjekty"]
    for subjekt in subjekty:
        jmeno = subjekt["obchodniJmeno"]
        ico_subjektu = subjekt["ico"]

        # Bonus: právní forma 
        kod_pf = subjekt.get("pravniForma")
        if kod_pf and len(polozky_ciselniku) > 0:
            pravni_forma_text = findlegalform(kod_pf, polozky_ciselniku)
            print(f"{jmeno}, {ico_subjektu}, {pravni_forma_text}")
        else:
            print(f"{jmeno}, {ico_subjektu}")
else:
    print("Vyhledávání selhalo (nebo nastala chyba při dotazu).")
