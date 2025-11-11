import re

texto = "Tengo 3 manzanas, 4.5 litros de agua y .75 kilos de pan."
numeros = re.findall(r'\d*\.\d+|\d+', texto)
numeros = [float(num) for num in numeros]
print(numeros)
