import os # importo el módulo os para manejar rutas de archivos
import json


def get_login_json(json_file='data_login.json'):
    current_file = os.path.dirname(__file__) # Obtengo la ruta del archivo actual
    json_file = os.path.join(current_file, '..', 'data', 'data_login.json') # Construyo la ruta al archivo JSON
    json_file = os.path.abspath(json_file) # Obtengo la ruta absoluta al archivo JSON para que pytest no tenga problemas al ejecutarse desde otra ubicación
    
    # Inicializo una lista para almacenar los casos de prueba usando los datos del JSON
    casos = []
    with open(json_file) as f:
        data = json.load(f)

    # Recorro las entradas del JSON y las agrego a la lista de casos
    for key, entry in data.items():
        username = entry['username']
        password = entry['password']
        login_bool = entry['login_bool']
        casos.append((username, password, login_bool))
    return casos