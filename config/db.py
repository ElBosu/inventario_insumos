import mysql.connector
from mysql.connector import pooling
import os
from dotenv import load_dotenv

load_dotenv()

# Crear pool de conexiones MySQL
connection_pool = pooling.MySQLConnectionPool(
    pool_name="inventario_pool",
    pool_size=5,
    host=os.getenv("MYSQL_HOST"),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DB")
)

def get_connection():
    try:
        return connection_pool.get_connection()
    except Exception as e:
        print("Error obteniendo conexión:", e)
        return None
