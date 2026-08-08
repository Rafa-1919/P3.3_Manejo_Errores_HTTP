import sys
import time
import requests


def manejar_respuesta(respuesta):
    """Evalúa el código de estado HTTP de la respuesta y despliega mensajes personalizados."""
    codigo = respuesta.status_code

    if codigo in (200, 201):
        print(f"✔ [ÉXITO {codigo}]: Operación realizada correctamente.")
        try:
            datos = respuesta.json()
            if isinstance(datos, list):
                print(f"   Datos recibidos ({len(datos)} elementos): {datos[:2]}")
            else:
                print(f"   Datos recibidos: {datos}")
        except ValueError:
            print(f"   Cuerpo de respuesta: {respuesta.text}")

    elif codigo == 400:
        print(
            "✖ [ERROR 400]: Solicitud incorrecta (Bad Request). Verifique los parámetros o el cuerpo enviado."
        )

    elif codigo == 401:
        print(
            "✖ [ERROR 401]: No autorizado (Unauthorized). Clave de API o Token faltante/inválido."
        )

    elif codigo == 404:
        print(
            "✖ [ERROR 404]: Recurso no encontrado (Not Found). Verifique la URL o el identificador solicitados."
        )

    elif codigo == 429:
        tiempo_espera = respuesta.headers.get("Retry-After", "X")
        print(
            f"✖ [ERROR 429]: Demasiadas peticiones (Too Many Requests). Favor de esperar {tiempo_espera} segundos."
        )

    elif codigo == 500:
        print(
            "✖ [ERROR 500]: Error interno del servidor (Internal Server Error). Ocurrió un fallo del lado del host remoto."
        )

    else:
        print(f"⚠ [CÓDIGO {codigo}]: Estado HTTP no categorizado explícitamente.")


def probar_codigos_http():
    """Realiza peticiones a endpoints controlados para simular los códigos de estado requeridos."""
    print("==========================================================")
    print("     MÓDULO DE PRUEBAS DE CÓDIGOS DE ESTADO Y ERRORES     ")
    print("==========================================================\n")

    HTTPBIN_URL = "https://httpbin.org/status"

    practicas = [
        ("Simulación Éxito 200", f"{HTTPBIN_URL}/200", "GET", None),
        (
            "Simulación Éxito 201 (Creación)",
            f"{HTTPBIN_URL}/201",
            "POST",
            {"item": "nodo_red"},
        ),
        (
            "Simulación Error 400 (Bad Request)",
            f"{HTTPBIN_URL}/400",
            "GET",
            None,
        ),
        (
            "Simulación Error 401 (Unauthorized)",
            f"{HTTPBIN_URL}/401",
            "GET",
            None,
        ),
        (
            "Simulación Error 404 (Not Found)",
            f"{HTTPBIN_URL}/404",
            "GET",
            None,
        ),
        (
            "Simulación Error 429 (Too Many Requests)",
            f"{HTTPBIN_URL}/429",
            "GET",
            None,
        ),
        (
            "Simulación Error 500 (Internal Server Error)",
            f"{HTTPBIN_URL}/500",
            "GET",
            None,
        ),
    ]

    for nombre, url, metodo, payload in practicas:
        print(f"--- Prueba: {nombre} ---")
        try:
            if metodo == "GET":
                res = requests.get(url, timeout=5)
            elif metodo == "POST":
                res = requests.post(url, json=payload, timeout=5)

            manejar_respuesta(res)

        except requests.exceptions.Timeout:
            print(
                "✖ [EXCEPCIÓN DE RED]: La petición excedió el tiempo máximo de espera (Timeout).",
                file=sys.stderr,
            )
        except requests.exceptions.ConnectionError:
            print(
                "✖ [EXCEPCIÓN DE RED]: Error de conexión. No fue posible establecer comunicación con el host.",
                file=sys.stderr,
            )
        except requests.exceptions.RequestException as e:
            print(f"✖ [EXCEPCIÓN GENERAL DE RED]: {e}", file=sys.stderr)

        print("----------------------------------------------------------\n")
        time.sleep(1)


if __name__ == "__main__":
    probar_codigos_http()