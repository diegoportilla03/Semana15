import requests

# URL con límite de 5 Pokémon
url = "https://pokeapi.co/api/v2/pokemon?limit=5"
response = requests.get(url)
data = response.json()

# 'results' es una lista con los nombres y URLs de los Pokémon
pokemones = data["results"]

print("Primeros 5 Pokémon:")
for p in pokemones:
    print("-", p["name"].capitalize())
