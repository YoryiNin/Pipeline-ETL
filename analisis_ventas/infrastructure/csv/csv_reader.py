import pandas as pd

class CSVReader:
    
    def leer(self, ruta):
        return pd.read_csv(ruta, encoding='utf-8')