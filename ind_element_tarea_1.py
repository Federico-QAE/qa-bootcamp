import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://cnt-c1883c72-7857-4bd0-9417-d68e5a4522cf.containerhub.tripleten-services.com/")

time.sleep(2)

# Añade aquí tus búsquedas y comandos print
payment_label = driver.find_element (By.CLASS_NAME,"pp-text")
print("Etiqueta de método de pago encontrada")

tariff_cards = driver.find_elements (By.CLASS_NAME,"tcard")
print("Tarjetas de tarifas encontradas:",len(tariff_cards))

driver.quit()