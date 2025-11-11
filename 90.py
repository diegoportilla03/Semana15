import re

texto = "Eres un tonto y un feo de verdad."
prohibidas = ["tonto", "feo"]
patron = r'\b(' + '|'.join(prohibidas) + r')\b'

texto_censurado = re.sub(patron, '***', texto, flags=re.IGNORECASE)
print(texto_censurado)
