import os

from analisis_ventas.infrastructure.csv.csv_reader import CSVReader
from analisis_ventas.infrastructure.database.sql_server_repository import SQLServerRepository
from analisis_ventas.application.use_cases.etl_ventas import ETLVentas

DB_SERVER = "LocalHost"
DB_NAME = "DB_Analisis_Ventas"
DB_USER = "Usuario21"
DB_PASS = "1234"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

rutas = {
    "productos": os.path.join(BASE_DIR, "data", "products.csv"),
    "clientes": os.path.join(BASE_DIR, "data", "customers.csv"),
    "ventas": os.path.join(BASE_DIR, "data", "orders.csv"),
    "detalleventa": os.path.join(BASE_DIR, "data", "order_details.csv"),
}

if __name__ == "__main__":

    print("Iniciando ETL de Ventas...\n")

    csv_reader = CSVReader()
    repository = SQLServerRepository(DB_SERVER, DB_NAME, DB_USER, DB_PASS)

    etl = ETLVentas(csv_reader, repository)
    etl.ejecutar(rutas)

    print("\nProceso finalizado correctamente")