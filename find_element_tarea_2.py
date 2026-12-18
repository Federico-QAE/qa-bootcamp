import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

# Abre la URL especificada en el navegador
driver.get("https://cnt-42e1827c-9ada-4ac3-a5d3-da0d94ad25d2.containerhub.tripleten-services.com/")

# Pausa la ejecución durante 2 segundos para que la página cargue por completo
time.sleep(2)

# Busca la imagen del logotipo de Urban Routes
logo_image = driver.find_element(By.CSS_SELECTOR, ".logo-image")

# Verifica que la imagen del logotipo de Urban Routes tenga el valor esperado en su atributo alt: "Urban".
verificacion_logo = logo_image.get_attribute("alt")
assert verificacion_logo in "Urban"

# Cierra el navegador y finaliza la sesión de WebDriver
driver.quit()