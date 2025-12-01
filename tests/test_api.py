import requests
import pytest
import pytest_check as check
from datetime import datetime # Importa datetime para trabajar con fechas
from conftest import logger, base_url

# pytest -m get -v    --> Comando para correr solo las pruebas marcadas con marker 'get'
# pytest -m post -v -s  --> el -s sirve para ver los print en consola
# pytest -m delete -v  --> para correr solo las pruebas marcadas con marker 'delete'
# pytest -k "user_workflow" -v -s  --> para correr solo la prueba específica por nombre

# Pruebas para validar respuestas API con los 5 niveles de validación
def validate_api_response(response, expected_status,
expected_fields=None, max_time=1.0):
    # Función helper para validar respuestas API con los 5 niveles.
    # Nivel 1: Status
    assert response.status_code == expected_status
    # Nivel 2: Headers
    if expected_status != 204: # 204 No Content puede no tener Content-Type
        assert 'application/json' in response.headers.get('Content-Type', '') # Si fuera un form sería 'application/x-www-form-urlencoded' en vez de 'application/json'
    # Nivel 3-4: Estructura y contenido (si hay expected_fields)
    if expected_fields and response.text:
        body = response.json()
        assert expected_fields <= set(body.keys())
    # Nivel 5: Performance - Tiempo de respuesta 
    assert response.elapsed.total_seconds() < max_time
    return response.json() if response.text else {}

# Tests de API organizados por tipo de operación
# Clase para pruebas GET
class TestGetUser:
    @pytest.mark.get # Prueba de tipo GET seteado en pytest marker en pytest.ini
    def test_get_response_code(self, base_url): # Base url viene de conftest.py en este caso 
        response = requests.get(f"{base_url}/users")
        data = validate_api_response(
            response=response,
            expected_status=200,
            expected_fields=[],
            max_time=2.0
        )
    
    @pytest.mark.get
    def test_get_response_data(self, base_url):
        response = requests.get(f"{base_url}/users")
        data = response.json()
        assert isinstance(data, list) # Verifica que la respuesta sea una lista = json
        assert len(data) > 0 # Verifica que la lista no esté vacía
        
        first_user = data[0]
        print(first_user)
        key_structure = ["id", "name", "username", "email", "address", "phone", "website"]
        for key in key_structure:
            assert key in first_user, f"campo {key} no está en el {first_user}"  # Verifica que cada campo/key esté en el primer usuario

# Clase para pruebas POST
class TestPostUser:
    @pytest.mark.post # Prueba de tipo POST seteado en pytest marker en pytest.ini
    def test_post_response_code(self, base_url):
        new_user = {
            "name": "Maui",
            "email": "test_mail@gmail.com",
            "username": "mtest",
            "createdAt": "2025-05-05"
        }
        response = requests.post(f"{base_url}/users", new_user)
        assert response.status_code == 201
        
        data = response.json()
        print(data)
        assert "id" in data  # Verifica que la respuesta contenga un ID para el nuevo usuario
        
        if "createdAt" in data:
            created_at = data["createdAt"]
            current_year = datetime.now().year # Obtiene el año actual
            assert str(current_year) in created_at, f"El año actual {current_year} no está en createdAt: {created_at}"  # Convierte current year a string y verifica si ese año coincide en createdAt y sino muestra mensaje de error

# Clase para pruebas DELETE
class TestDeleteUser:
    @pytest.mark.delete
    def test_delete_user(self, base_url):
        response = requests.delete(f"{base_url}/users/1")
        print("Status code:", response.status_code)
        data = response.json()
        print(data)
        assert response.status_code == 200
        assert response.text == "{}"

# Clase para pruebas encadenadas: GET, POST, DELETE
class TestUserWorkflow:
    def test_user_workflow(self, base_url):
        logger.info("Tests encadenados: get, post, delete")
        
        logger.info("1. GET users")
        response = requests.get(f"{base_url}/users")
        data = response.json()
        check.equal(response.status_code, 200) # Equal de pytest_check para continuar aún si falla
        check.is_true(len(data) > 0) # Revisa que la lista no esté vacía
        
        logger.info("2. POST new user")
        new_user = {
            "name": "bob",
            "email": "test_bob@gmail.com"
        }
        response = requests.post(f"{base_url}/users", json=new_user)
        check.equal(response.status_code, 201) # Verifica que la creación fue exitosa
        
        logger.info("3. DELETE the new user")
        created_user = response.json()
        user_id = created_user.get("id")
        response = requests.delete(f"{base_url}/users/{user_id}")
        check.equal(response.status_code, 200) # JSONPlaceholder devuelve 200 OK en vez de 204 
        check.equal(response.text.strip(), "{}") # Verifica que la respuesta sea un objeto vacío {}
