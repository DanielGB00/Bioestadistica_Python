import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# Cargar configuración
load_dotenv()

# Configurar conexión
url = URL.create(
    "postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

# Crear motor de conexión reutilizable
engine = create_engine(
    url,
    pool_pre_ping=True
)

def probar_conexion():
    with engine.connect() as conn:
        resultado = conn.exec_driver_sql(
            "SELECT version()"
        )
        print(resultado.scalar())

if __name__ == "__main__":
    probar_conexion()
