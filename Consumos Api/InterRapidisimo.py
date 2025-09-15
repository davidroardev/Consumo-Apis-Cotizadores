import requests
import json 

def get_interrapidisimo_cities():
    """"Funcion que consume API de interrapididsimo y retorna los datos de las ciudades segun su formato"""
    url = 'https://www3.interrapidisimo.com/Apicontroller/api/ParametrosFramework/ObtenerLocalidadesNoPaisNoDepartamentoColombia'
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.HTTPError as http_err:
        print(f"Ocurrio un error HTTP", {http_err})
    except requests.exceptions.ConnectionErrror as conn_err:
        print(f"Ocurrio un error de conexion", {conn_err})
    except requests.exceptions.Timeout as time_err:
        print(f"La solicitud tardo mucho tiempo en responder", {time_err})
    except requests.exceptions.RequestException as e:
        print ("Error al consumir la Api", {e})


def clean_information(data, claves_a_guardar):
    """Toma la respuesta de la api y quita todo la informaicon no necesaria"""

    cleaned_data = []
    for item in data:
        data_filtered = {clave: item.get(clave) for clave in claves_a_guardar}
        cleaned_data.append(data_filtered)
    return cleaned_data

def main():
    api_data = get_interrapidisimo_cities()
    claves_a_guardar = ['NombreCompleto','NombreCorto','NombreAncestroPGrado'] 
    final_data = clean_information(api_data,claves_a_guardar)
    print(json.dumps(final_data, indent = 4))

if __name__=='__main__':
    main()