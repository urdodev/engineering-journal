import sys
import requests

if len(sys.argv) < 2:
    print("Uso python pokemon.py <nombre>", file= sys.stderr)
    sys.exit(1)
else:
    nombre = sys.argv[1]

URL = f"https://pokeapi.co/api/v2/pokemon/{nombre}"

response = requests.get(URL, timeout=10)
datos = response.json()
try:
    dict = {"Nombre": f"{datos["name"]}", "Altura": f"{datos["height"]/10} m", "Peso": f"{datos["weight"]/10} kg", "Tipo": [dato["type"]["name"] for dato in datos["types"]]}

    for clave, valor in dict.items():
        print(clave,":", valor)
    sys.exit(0)
except KeyError:
    print("El nombre no existe")
    sys.exit(1)

