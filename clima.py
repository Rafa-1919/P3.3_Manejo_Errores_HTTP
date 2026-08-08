import os
import sys
import requests
from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

API_KEY = os.getenv("API_KEY")


def consultar_clima():
    print("==========================================================")
    print("      CONSULTA METEOROLÓGICA - OPENWEATHERMAP API       ")
    print("==========================================================\n")

    if not API_KEY or API_KEY == "ingresa_tu_api_key_de_openweathermap_aqui":
        print(
            "✖ ERROR: No se encontró una API_KEY válida en el archivo .env.",
            file=sys.stderr,
        )
        sys.exit(1)

    ciudad = input("Ingrese el nombre de la ciudad a consultar: ").strip()

    if not ciudad:
        print("✖ ERROR: Debe ingresar el nombre de una ciudad.", file=sys.stderr)
        sys.exit(1)

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": ciudad, "appid": API_KEY, "units": "metric", "lang": "es"}

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 401:
            print(
                "\n✖ ERROR (401 Unauthorized): API Key inválida o no activada en el servidor.",
                file=sys.stderr,
            )
            print(
                "   Si la clave es muy reciente, puede tardar hasta 15 min en activarse.",
                file=sys.stderr,
            )
            return
        elif response.status_code == 404:
            print(
                f"\n✖ ERROR (404 Not Found): La ciudad '{ciudad}' no fue encontrada.",
                file=sys.stderr,
            )
            return

        response.raise_for_status()
        datos = response.json()

        temp_actual = datos["main"]["temp"]
        sensacion = datos["main"]["feels_like"]
        humedad = datos["main"]["humidity"]
        descripcion = datos["weather"][0]["description"]
        pais = datos["sys"]["country"]
        nombre_ciudad = datos["name"]

        print("\n----------------------------------------------------------")
        print(f" RESULTADOS METEOROLÓGICOS: {nombre_ciudad.upper()}, {pais}")
        print("----------------------------------------------------------")
        print(f" • Temperatura actual:   {temp_actual} °C")
        print(f" • Sensación térmica:    {sensacion} °C")
        print(f" • Humedad relativa:     {humedad}%")
        print(f" • Condición del clima:  {descripcion.capitalize()}")
        print("----------------------------------------------------------\n")

    except requests.exceptions.Timeout:
        print(
            "\n✖ ERROR: Tiempo de espera agotado (Timeout).", file=sys.stderr
        )
    except requests.exceptions.ConnectionError:
        print(
            "\n✖ ERROR: Fallo de conexión. Verifica tu acceso a red.",
            file=sys.stderr,
        )
    except requests.exceptions.RequestException as err:
        print(f"\n✖ ERROR INESPERADO: {err}", file=sys.stderr)


if __name__ == "__main__":
    consultar_clima()