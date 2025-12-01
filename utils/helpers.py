from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

URL = 'https://www.saucedemo.com/'
USERNAME = 'standard_user'
PASSWORD = 'secret_sauce'

# Helper para inicializar el driver
def get_driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.implicitly_wait(5)
    return driver

# Helper para obtener rutas de archivos
def get_file_path(file_name, folder="data"):
    #Ruta Relativa
    current_file = os.path.dirname(__file__) #EL ARCHIVO DONDE ESTOY
    file_path = os.path.join(current_file,"..",folder,file_name)
    #../data/data_login.json=> rel
    return os.path.abspath(file_path)