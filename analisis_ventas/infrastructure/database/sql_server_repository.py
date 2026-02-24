import pyodbc

class SQLServerRepository:

    def __init__(self, server, database, user, password):
        self.server = server
        self.database = database
        self.user = user
        self.password = password

    def get_connection(self):
        conn_str = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={self.server};DATABASE={self.database};"
            f"UID={self.user};PWD={self.password}"
        )
        return pyodbc.connect(conn_str)

    def limpiar_tabla(self, tabla):
        conn = self.get_connection()
        cur = conn.cursor()
        try:
            cur.execute(f"DELETE FROM AnalisisVentas.{tabla}")
            conn.commit()
            print(f"Tabla {tabla} limpiada")
        finally:
            cur.close()
            conn.close()

    # =========================================
    # MÉTODO PARA INSERTAR DATAFRAME (soporta identity)
    # =========================================
    def insertar_dataframe(self, df, tabla, identity=False):

        if df is None or df.empty:
            print(f"No hay datos para insertar en {tabla}")
            return

        conn = self.get_connection()
        cur = conn.cursor()

        try:
            if identity:
                cur.execute(f"SET IDENTITY_INSERT AnalisisVentas.{tabla} ON")

            columnas = ', '.join(df.columns)
            placeholders = ', '.join(['?'] * len(df.columns))

            sql = f"INSERT INTO AnalisisVentas.{tabla} ({columnas}) VALUES ({placeholders})"

            cur.executemany(sql, [tuple(x) for x in df.values])

            if identity:
                cur.execute(f"SET IDENTITY_INSERT AnalisisVentas.{tabla} OFF")

            conn.commit()
            print(f"{len(df)} filas insertadas en {tabla}")

        except Exception as e:
            conn.rollback()
            print(f"Error insertando en {tabla}: {e}")
            raise

        finally:
            cur.close()
            conn.close()