"""
Reto Integrador - Motor Minimalista de Middlewares y Dispatcher de Eventos

Junta todo el cuaderno en un solo objeto:
  - *args / **kwargs      -> registrar y emitir eventos con datos libres
  - valores por defecto    -> detener_en_error=False
  - desempaquetado         -> callback(**payload_limpio)
  - recursión              -> _limpiar_payload() limpia strings anidados

Es una versión simplificada del patrón "pub/sub" que usan los Webhooks
de Stripe o el EventEmitter de Node.js: te suscribes a un evento por
nombre, y cuando alguien lo "emite", todos los suscriptores reaccionan.
"""


class EventDispatcher:
    def __init__(self, detener_en_error=False):
        self.detener_en_error = detener_en_error
        self._listeners = {}

    def registrar(self, nombre_evento, callback):
        self._listeners.setdefault(nombre_evento, []).append(callback)

    def _limpiar_payload(self, payload):
        """Recorre el payload recursivamente y quita espacios sobrantes."""
        if isinstance(payload, dict):
            return {clave: self._limpiar_payload(valor) for clave, valor in payload.items()}
        if isinstance(payload, list):
            return [self._limpiar_payload(item) for item in payload]
        if isinstance(payload, str):
            return payload.strip()
        return payload

    def emitir(self, nombre_evento, **payload):
        payload_limpio = self._limpiar_payload(payload)

        for callback in self._listeners.get(nombre_evento, []):
            try:
                callback(**payload_limpio)
            except Exception as error:
                print(f"Error en listener de '{nombre_evento}': {error}")
                if self.detener_en_error:
                    raise


def on_usuario_creado(nombre, email):
    print(f"Bienvenida enviada a {nombre} <{email}>")


if __name__ == "__main__":
    dispatcher = EventDispatcher(detener_en_error=False)
    dispatcher.registrar("usuario_creado", on_usuario_creado)

    dispatcher.emitir("usuario_creado", nombre="  Karla  ", email=" karla@clow.dev ")
