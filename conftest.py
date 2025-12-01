import os
import pytest
import logging
import pathlib
from utils.helpers import get_driver
from datetime import datetime

# Configuración del logging
path_dir = pathlib.Path('logs')
path_dir.mkdir(exist_ok=True)

logging.basicConfig(
    filename=path_dir/'historial.log', # Ruta del archivo log
    level=logging.INFO, # INFO y superiores
    format='%(asctime)s %(levelname)s %(name)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger('talentolab') # logges específico que usarán los tests

# Fixture para el driver de Selenium
@pytest.fixture
def driver():
    # Llama a get_driver de utils/helpers.py
    driver = get_driver()
    yield driver
    driver.quit()

# Fixture para la URL base de las pruebas API
@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com/"

# Personalización del reporte HTML
def pytest_html_report_title(report):
    report.title = "TalentoLab - Resumen de ejecución de las Pruebas"

def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend(["<p>Suite UI + API completa</p>"])

def pytest_html_results_table_header(cells):
    # Añadimos una columna 'URL' justo después de 'Test ID'.
    cells.insert(2, 'URL')

def pytest_html_results_table_row(report, cells):
    # Rellenamos la columna con la URL almacenada en el atributo 'page_url'.
    cells.insert(2, getattr(report, 'page_url', '-'))


# Carpeta y configuración para capturas de pantalla automáticas al fallar un test
SCREENSHOTS_DIR = "reports/screenshots"

def pytest_runtest_makereport(item, call):
    """Toma captura automática si un test falla."""
    if call.when == "call":   # solo al finalizar la ejecución del test
        if call.excinfo is not None:  # hubo error
            driver = item.funcargs.get("driver", None)
            if driver:
                # Crear carpeta si no existe
                os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

                # Nombre del archivo
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                test_name = item.name
                filename = f"{test_name}_{timestamp}.png"
                filepath = os.path.join(SCREENSHOTS_DIR, filename)

                driver.save_screenshot(filepath)
                print(f"\n[Screenshot saved] {filepath}")