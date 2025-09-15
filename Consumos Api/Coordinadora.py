import json
import requests

def get_coordinadora_cities():
    """Funcion que consume Api de Coordinadora y retorna los datos de las ciudades segun su formato"""
    url = 'https://coordinadora.com/wp-json/rgc/v1/cities'
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        print(json.dumps(data,indent=4))
        print(type(data))
        return data.get("data",[])
    except requests.exceptions.HTTPError as http_err:
        print(f"Ocurrio un error HTTP", {http_err})
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Ocurrio un error de conexion", {conn_err})
    except requests.exceptions.Timeout as time_err:
        print(f"La solicitud tardo mucho tiempo en responder", {time_err})
    except requests.exceptions.RequestException as e:
        print ("Error al consumir la Api", {e})

def clean_data(data):
    """toma la informacion de la api y quita todo lo que no sea necesario"""
    cleaned_data = []
    for item in data:
        nombre = item.get("nombre","")
        
        departamento = item.get("departamento",{})
        depto_abreviado = departamento.get("abreviado","")
        nombre_departamento = departamento.get("nombre","")
        nombre_ciudad_coordi = f"{nombre}{depto_abreviado}"

        data_filtered ={
            "NombreCiudad": nombre,
            "NombreDepartamento":nombre_departamento,
            "NombreCiudadCoordi": nombre_ciudad_coordi
        }
        cleaned_data.append(data_filtered)
    print(json.dumps(cleaned_data,indent=4))

api_data = get_coordinadora_cities()
clean_data(api_data)
