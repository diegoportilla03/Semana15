import re

contraseña = "Python2025"
if (len(contraseña) >= 8 and
    re.search(r'[A-Z]', contraseña) and
    re.search(r'[a-z]', contraseña) and
    re.search(r'[0-9]', contraseña)):
    print("Contraseña segura")
else:
    print("Contraseña insegura")
