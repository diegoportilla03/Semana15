import re

texto = "Mis correos son juan@gmail.com, ana@yahoo.com y prueba@outlook.com"
usuarios = re.findall(r'([\w\.-]+)@', texto)
print(usuarios)
