"""
Ejercicio 4.1 - Inyección de Configuraciones desde JSON / Diccionario

Idea clave: **config toma un diccionario y lo "revienta" en argumentos
con nombre automáticamente, sin escribir cada uno a mano. Es el mismo
patrón que usan librerías como SQLAlchemy o psycopg2 para conectarse a
bases de datos a partir de un archivo config.json.
"""


def inicializar_db(host, puerto, db_name, usuario, password):
    return f"Conectando a {db_name}@{host}:{puerto} como {usuario}"


config = {
    "host": "cluster-db.internal",
    "puerto": 5432,
    "db_name": "production_v2",
    "usuario": "app_user",
    "password": "S3cur3P@ss!",
}

if __name__ == "__main__":
    print(inicializar_db(**config))
