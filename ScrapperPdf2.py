import camelot 
import pandas as pd

def read_pdf_table(ruta_archvivo):
    tables = camelot.read_pdf(ruta_archvivo, pages='all', flavor ='lattice', suppress_stdout = True)

    scraped_data = []

    for table in tables:
        data_frame = table.df
        for _,row in data_frame.iterrows():
            try:
                codigo = row[0]
                nombre = row[1]
                departamento = row[2]
                
                util_data = {
                    "Nombre":nombre,
                    "departamento":departamento,
                    "codigo":codigo
                }   
            except:
                print("Fila malformada:", row)
                continue
            scraped_data.append(util_data)
        
        print(scraped_data)

read_pdf_table('Archivos/codigos_municipios_dane.pdf')
