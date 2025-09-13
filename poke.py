import requests

BASE = "https://pokeapi.co/api/v2/pokemon/"

def fetch_pokemon(identifier):
    url = f"{BASE}{identifier}/"
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()  # lanza error si status != 200
        data = resp.json()
        return {
            "id": data["id"],
            "name": data["name"],
            "types": [t["type"]["name"] for t in data["types"]],
            "sprite": data["sprites"]["front_default"]
        }
    except requests.HTTPError as e:
        return {"error": f"HTTP error {resp.status_code}", "identifier": identifier}
    except requests.RequestException as e:
        return {"error": str(e), "identifier": identifier}

def main():
    # incluimos un id inválido y un nombre erróneo
    identifiers = [1, 2, 3, "pikachu", "pikachu1234"]
    results = [fetch_pokemon(i) for i in identifiers]

    for r in results:
        if "error" in r:
            print(f"❌ Error con '{r['identifier']}': {r['error']}")
        else:
            print(f"✅ #{r['id']:03d} {r['name'].title()} - Types: {', '.join(r['types'])}")

if __name__ == "__main__":
    main()
