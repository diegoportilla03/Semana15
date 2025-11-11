import requests

# Pedimos un número al usuario
numero = input("Escribe un número: ")

# Construimos la URL usando f-string
url = f"https://numbersapi.com/{numero}?json"

# Hacemos la petición a la API
response = requests.get(url)
data = response.json()

# Mostramos el texto de la trivia
print("Dato curioso:", data["text"])
