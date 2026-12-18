import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# Inicia una sesión de Chrome y guarda su objeto driver
driver = webdriver.Chrome()

driver.get("https://cnt-42e1827c-9ada-4ac3-a5d3-da0d94ad25d2.containerhub.tripleten-services.com/")

time.sleep(2)

# Añade aquí tus comandos de búsqueda
from_field = driver.find_element(By.CSS_SELECTOR, "#from")
print ("Campo desde enocntrado")
placeholder = from_field.get_attribute("placeholder")
print (placeholder)

modes = driver.find_elements(By.CSS_SELECTOR, ".mode")
print("Opciones de modo encontradas:", len(modes))

driver.quit()