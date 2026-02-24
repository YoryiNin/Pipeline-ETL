import pandas as pd

class ETLVentas:

    def __init__(self, csv_reader, repository):
        self.csv_reader = csv_reader
        self.repository = repository


    # ==============================
    # TRANSFORMACIONES
    # ==============================

    def transformar_productos(self, df):
        df = df.rename(columns={
            'ProductID': 'ProductID',
            'ProductName': 'Nombre',
            'Category': 'Categoria',
            'Price': 'Precio',
            'Stock': 'Stock'
        })

        df['Precio'] = pd.to_numeric(df['Precio'], errors='coerce')
        df['Stock'] = pd.to_numeric(df['Stock'], errors='coerce').fillna(0).astype(int)
        df['Nombre'] = df['Nombre'].str.strip()
        df['Categoria'] = df['Categoria'].str.strip()

        df = df.drop_duplicates(subset=['ProductID'])
        return df


    def transformar_clientes(self, df):
        df = df.rename(columns={
            'CustomerID': 'ClienteID',
            'FirstName': 'Nombre',
            'LastName': 'Apellido',
            'Email': 'Email',
            'Phone': 'Telefono',
            'City': 'Ciudad',
            'Country': 'Pais'
        })

        df['Email'] = df['Email'].str.lower().str.strip()
        df['Telefono'] = df['Telefono'].astype(str).str.replace(r'\D', '', regex=True)

        for col in ['Nombre', 'Apellido', 'Ciudad', 'Pais']:
            df[col] = df[col].str.strip()

        df = df.drop_duplicates(subset=['ClienteID'])
        return df


    def transformar_ventas(self, df):
        df = df.rename(columns={
            'OrderID': 'VentaID',
            'CustomerID': 'ClienteID',
            'OrderDate': 'Fecha',
            'Status': 'Estado'
        })

        df['Fecha'] = pd.to_datetime(df['Fecha'], errors='coerce').dt.date
        df['Estado'] = df['Estado'].fillna('Pendiente').str.strip()
        df['Total'] = 0.0

        df = df.drop_duplicates(subset=['VentaID'])
        return df


    def transformar_detalle(self, df):
        df = df.rename(columns={
            'OrderID': 'VentaID',
            'ProductID': 'ProductID',
            'Quantity': 'Cantidad',
            'TotalPrice': 'Subtotal'
        })

        df['Cantidad'] = pd.to_numeric(df['Cantidad'], errors='coerce').fillna(0).astype(int)
        df['Subtotal'] = pd.to_numeric(df['Subtotal'], errors='coerce')

        df = df[(df['Cantidad'] > 0) & (df['Subtotal'] > 0)]
        return df


    def calcular_totales(self, ventas_df, detalle_df):
        totales = detalle_df.groupby('VentaID')['Subtotal'].sum().reset_index()
        totales.columns = ['VentaID', 'Total']

        ventas_df = ventas_df.drop('Total', axis=1)
        ventas_df = ventas_df.merge(totales, on='VentaID', how='left')
        ventas_df['Total'] = ventas_df['Total'].fillna(0)

        return ventas_df


    # ==============================
    # EJECUCIÓN
    # ==============================

    def ejecutar(self, rutas):

        print("Iniciando ETL...")

        #  Leer CSV
        df_prod = self.csv_reader.leer(rutas["productos"])
        df_cli = self.csv_reader.leer(rutas["clientes"])
        df_vent = self.csv_reader.leer(rutas["ventas"])
        df_det = self.csv_reader.leer(rutas["detalleventa"])

        #  Transformar
        df_prod = self.transformar_productos(df_prod)
        df_cli = self.transformar_clientes(df_cli)
        df_vent = self.transformar_ventas(df_vent)
        df_det = self.transformar_detalle(df_det)

        #  Calcular totales
        df_vent = self.calcular_totales(df_vent, df_det)

        #  Limpiar tablas (orden correcto por FK)
        for tabla in ["DetalleVenta", "Ventas", "Clientes", "Productos"]:
            self.repository.limpiar_tabla(tabla)

        #  Insertar datos
        #  IMPORTANTE: Activar identity donde corresponde
        self.repository.insertar_dataframe(df_cli, "Clientes", identity=True)
        self.repository.insertar_dataframe(df_prod, "Productos", identity=True)
        self.repository.insertar_dataframe(df_vent, "Ventas", identity=True)
        self.repository.insertar_dataframe(df_det, "DetalleVenta", identity=False)

        print("ETL finalizado correctamente")