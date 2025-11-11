import requests
import json

# Hacemos la petición a una API pública (GitHub en este caso)
url = "https://api.github.com"
response = requests.get(url)

# Convertimos la respuesta a formato JSON (diccionario de Python)
data = response.json()

# Guardamos la respuesta en un archivo 'respuesta.json' con formato legible
with open("respuesta.json", "w", encoding="utf-8") as archivo:
    json.dump(data, archivo, ensure_ascii=False, indent=4)

print("Respuesta guardada correctamente en 'respuesta.json'")
