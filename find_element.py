import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# Inicia una sesión de Chrome y guarda su objeto driver
driver = webdriver.Chrome()

driver.get("https://cnt-c1883c72-7857-4bd0-9417-d68e5a4522cf.containerhub.tripleten-services.com/")

time.sleep(2)

# Añade aquí tus comandos de búsqueda
from_field = driver.find_element(By.CSS_SELECTOR, "#from")
print ("Campo desde enocntrado")

modes = driver.find_elements(By.CSS_SELECTOR, ".mode")
print("Opciones de modo encontradas:", len(modes))

driver.quit()