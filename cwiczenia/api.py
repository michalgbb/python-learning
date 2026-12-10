import requests
import json #json.dumps(), indent = 2(dwie kolumny wyswietlania)

def main():

    try:
        respons = requests.get("https://api.artic.edu/api/v1/artworks/search", {"q": "monet"})
        # q oznacz query dla tego api tylko dla tego - dokumentacja, monet to artysta. Zamiast
        #monet mozesz dodac zmienna przez input i poprosic usera o artyste.
    except requests.HTTPError:
        print("Nie moge ukończyć zapytania")
        return
    
    # content = json.dumps(respons.json(), indent = 2) #wyswietla nam json ladniej 2 kolumny
    # print(content)
    content = respons.json()
    for result in content["data"]:
        print(f"* {result["title"]}")

main()
