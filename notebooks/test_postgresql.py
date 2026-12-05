import psycopg
import sqlalchemy
import pandas as pd

print("Psycopg:", psycopg.__version__)
print("SQLAlchemy:", sqlalchemy.__version__)
print("Pandas:", pd.__version__)

# Comprobar entorno
print("Entorno preparado para PostgreSQL")

import os
from pathlib import Path
from dotenv import load_dotenv

# Localizar la raíz del proyecto
RAIZ = Path(__file__).resolve().parents[1]

# Cargar variables de entorno
load_dotenv(RAIZ / ".env")

# Comprobar configuración
print("Host:", os.getenv("DB_HOST"))
print("Puerto:", os.getenv("DB_PORT"))
print("Base de datos:", os.getenv("DB_NAME"))
print("Usuario:", os.getenv("DB_USER"))

print("Contraseña configurada:",
      bool(os.getenv("DB_PASSWORD")))

# =====================================================
# CONFIGURAR RUTA RAÍZ DEL PROYECTO
# =====================================================

from pathlib import Path
import sys

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent

if str(RAIZ_PROYECTO) not in sys.path:
    sys.path.insert(0, str(RAIZ_PROYECTO))

# =====================================================
# IMPORTAR MÓDULOS DEL PROYECTO
# =====================================================

from src.conexion.postgresql import engine

import pandas as pd

# Prueba
from IPython.display import display
from src.conexion.postgresql import engine
import pandas as pd

df = pd.read_sql(
    'SELECT * FROM public."individual_SQL"',
    engine
)

display(df.head())