import re

texto = "Mis cumpleaños son 01/01/2025, 23/05/2023 y 5/12/2024."
fechas = re.findall(r'\b\d{1,2}/\d{1,2}/\d{4}\b', texto)
print(fechas)
