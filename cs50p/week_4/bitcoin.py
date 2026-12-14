import requests
import sys
import json
# import os
# from dotenv import load_dotenv

# load_dotenv()  # wczytuje zmienne z pliku .env do systemu
# key = os.getenv("COINCAP_API_KEY")

if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")
    
try:
    key = "4268b890178bde29387ad4759c79d06329fef8662c873e7f6d6a574720cc38ef"

    symbol = "bitcoin"
    
    response = requests.get(
        f"https://rest.coincap.io/v3/assets/{symbol}", 
        params={"apiKey": key} # bo w dokumentach apiKey=<key>
    )
    
    # wyzej podajesz parametr za nazwa programu a ponizej, gdyby bylo wiecej parametrow jest 
    #lepsza praktyka

    # respons = requests.get(
    #     f"https://rest.coincap.io/v3/assets/{symbol}",
    #     params={"apiKey": key}
    # )

    # autoryzacja z kluczem, kotry nie jest w linku, 
    # tylko przesyla sie w nagłówku w sposob szyfrowany. PONIŻEJ 2 sposób

    # headers = {"Authorization": f"Bearer {key}"}
    # response = requests.get(
    #     f"https://rest.coincap.io/v3/assets/{symbol}", 
    #     headers=headers
    # )

    response.raise_for_status() #wylapanie bledy zanim porgram zacznie przewarzac dane
    # o = json.dumps(response.json(), indent=2), sprawdzenie struktury
    o = response.json()
    cena = float(o["data"]["priceUsd"]) * float(sys.argv[1])  #cena normalna razy ilosc z komendy
    cena = f"${cena:,.4f}" #zapis us + cztery miejsca po przecinku + znak dolara
    print(cena)
    # print(o)

except requests.RequestException:
    sys.exit("Błąd pobierania danych")
except ValueError:
    sys.exit("Command-line argument is not a number")

        
