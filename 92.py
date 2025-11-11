import re

parrafo = "Hola. ¿Cómo estás? ¡Espero que bien!"
oraciones = re.split(r'[.!?]+', parrafo)
for oracion in oraciones:
    if oracion.strip():
        print(oracion.strip())
