import camelot
import pandas as pd 

def read_pdf_tables(file_path):
    lattice_tables = camelot.read_pdf(file_path, flavor='lattice', suppress_stdout= True, pages ='all')

    codigo_ciudad = []

    for table in lattice_tables:
        df = table.df
        for _, row in df.iterrows():
            if row[0] == "NOMBRE_DEPTO" or "Total" in row[0]:
                continue
            try:
                codigos = str(row[2]).split("\n")
                municipios = str(row[3]).split("\n")
                nombres = str(row[4]).split("\n")
                for codigo, municipio, nombre in zip(codigos, municipios, nombres):
                    util_data = {
                        "Codigo":codigo,
                        "Municipio":municipio,
                        "Nombre":nombre
                    }
            except:
                continue
            
            codigo_ciudad.append(util_data)
            print(codigo_ciudad)

read_pdf_tables('Archivos/subregiones.pdf')