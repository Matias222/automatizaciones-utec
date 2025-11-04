from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
import time
import random
import os
from dotenv import load_dotenv

load_dotenv()

CORREO = os.getenv('CORREO')
CONTRA = os.getenv('CONTRA')

def initialize_driver():
    options = uc.ChromeOptions()
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-gpu')
    options.add_argument('--start-maximized')
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-infobars')
    options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    driver = uc.Chrome(options=options, version_main=None)
    driver.set_window_size(1920, 1080)
    return driver

def human_delay():
    """Simula delays humanos aleatorios"""
    time.sleep(random.uniform(0.5, 1.5))

def login(driver):
    wait = WebDriverWait(driver, 20)

    # Esperar a que los elementos estén presentes
    username_input = wait.until(EC.presence_of_element_located((By.NAME, "email")))
    human_delay()

    password_input = wait.until(EC.presence_of_element_located((By.NAME, "password")))
    human_delay()

    try:
        # .get_attribute("value") devuelve el texto actual del input
        if username_input.get_attribute("value"):
            username_input.clear()
            human_delay()
        if password_input.get_attribute("value"):
            password_input.clear()
            human_delay()
    except Exception:
        # fallback: intentar clear() de todas formas
        try:
            username_input.clear()
            password_input.clear()
        except Exception:
            pass

    # Escribir como humano, carácter por carácter
    for char in CORREO:
        username_input.send_keys(char)
        time.sleep(random.uniform(0.05, 0.15))

    human_delay()

    for char in CONTRA:
        password_input.send_keys(char)
        time.sleep(random.uniform(0.05, 0.15))

    human_delay()

    login_button = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(., 'Iniciar Sesión')]")
    ))
    login_button.click()
    return driver


def crear_paciente(driver):

    wait = WebDriverWait(driver, 20)

    login_button = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(., 'Nuevo Paciente')]")
            ))
    login_button.click()

    input_field = wait.until(EC.presence_of_element_located(
    (By.XPATH, "//input[@placeholder='Escriba aquí...']")
    ))
    
    input_field.send_keys("71480053")

    time.sleep(2)

    completar_button = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(., 'Completar')]")
            ))

    completar_button.click()

    time.sleep(3)
    #driver.execute_script("document.body.style.zoom='0.7'")
    driver.execute_script("window.scrollBy(0, 500)")

    guardar_button = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(., 'Guardar')]")
        ))

    guardar_button.click()

    time.sleep(10)

def main():
    driver = initialize_driver()
    driver.get("https://app.doctoc.health/ingreso")

    # Esperar más tiempo para que la página cargue completamente
    time.sleep(7)

    # Simular movimiento del mouse y scroll
    driver.execute_script("window.scrollTo(0, 100);")
    time.sleep(random.uniform(0.5, 1))
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(random.uniform(0.5, 1))

    #driver.execute_script("document.body.style.zoom='0.'")
    time.sleep(random.uniform(1, 2))

    driver = login(driver)
    time.sleep(10)
    print(driver.current_url)

    if driver.current_url == "https://app.doctoc.health/pacientes":

        time.sleep(4)

        crear_paciente(driver)

        cadena_current="https://app.doctoc.health/pacientes/ZjZdfjCKv5BzBzhBkAyl"

        if(cadena_current.split("/")[-1]!="pacientes"):
            print("Creacion exitosa")
            
        print("Login Successful")
    else:
        print("Login Failed")


if __name__ == "__main__":
    main()