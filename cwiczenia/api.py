import requests
import json

def main():
    name = input("Artysta: ")
    try:
        response = requests.get(
            "https://itunes.apple.com/search",
            params={"term": name, "limit": 1}
        )
        response.raise_for_status()
    except requests.HTTPError:
        print("Couldn't complete request!")
        return

    # content = response.json()
    # for result in content["results"]:
    #     print(f"* {result['trackName']}") to wyswietla nazwy a ponizej masz podglad json, to
    # albo to ponizej 


    o = json.dumps(response.json(), indent=2)
    print(o)

main()

