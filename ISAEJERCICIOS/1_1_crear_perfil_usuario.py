"""
Ejercicio 1.1 - Sistema de Registro de Usuarios y Validación de Roles

Idea clave: valida lo "peligroso" (el email) ANTES de armar el objeto,
no después. Es el mismo criterio que usa Stripe en su SDK de clientes:
si algo obligatorio viene mal, cortas ahí mismo y no sigues construyendo
nada con datos corruptos.
"""


def crear_perfil_usuario(nombre, email, rol):
    if "@" not in email:
        return f"Error: el email '{email}' no es válido, falta el símbolo @"

    return {
        "nombre": nombre,
        "email": email,
        "rol": rol,
    }


if __name__ == "__main__":
    print(crear_perfil_usuario("Laura Gómez", "laura@empresa.com", "Desarrolladora"))
    print(crear_perfil_usuario(rol="Admin", nombre="Carlos", email="carlos_sin_arroba"))
