import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://cnt-dc673467-259a-4be4-b37f-644ff139e11f.containerhub.tripleten-services.com/")
wait = WebDriverWait(driver, 10)

#Espera explicita de presencia
from_field = wait.until(EC.presence_of_element_located((By.ID, "from")))
placeholder = from_field.get_attribute("placeholder")
print(placeholder)

#Espera explicita de visibilidad
from_field = wait.until(EC.visibility_of_element_located((By.ID, "from")))

#Espera explicita de boton habilitado
fullscreen_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".gm-fullscreen-control")))
fullscreen_button.click()
print("Clic ejecutado")

time.sleep(3)

driver.quit()