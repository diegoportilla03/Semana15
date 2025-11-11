import re

correo = "ejemplo@gmail.com"
if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', correo):
    print("Válido")
else:
    print("Inválido")
