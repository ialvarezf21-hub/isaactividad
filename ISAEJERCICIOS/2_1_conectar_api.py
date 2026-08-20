"""
Ejercicio 2.1 - Configuración Segura de Conexión HTTP / API

Idea clave: solo lo verdaderamente obligatorio (la url) va sin valor por
defecto. Todo lo demás tiene un valor "razonable" para que quien use tu
función no tenga que pensar en detalles de bajo nivel. Así arman sus
clientes de API empresas como Stripe o Twilio.
"""


def conectar_api(url, timeout=30, retries=3, use_ssl=True):
    protocolo = "https" if use_ssl else "http"
    return f"CONNECT {protocolo}://{url} [timeout={timeout}s, retries={retries}]"


if __name__ == "__main__":
    print(conectar_api("api.pagos.com"))
    print(conectar_api("api.interno.com", timeout=5, use_ssl=False))
