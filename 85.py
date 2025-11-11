import re

texto = "Hola Mundo, este es un Ejemplo de Expresiones Regulares en Python."
palabras = re.findall(r'\b[A-Z][a-zA-Z]*', texto)
print(palabras)
