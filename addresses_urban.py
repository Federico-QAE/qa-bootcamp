import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://cnt-8794eabb-65dc-42f7-a8aa-38ddda45f547.containerhub.tripleten-services.com/")

wait = WebDriverWait(driver, 10)

from_field = wait.until(
    EC.visibility_of_element_located((By.ID, "from"))
)
to_field = wait.until(
    EC.visibility_of_element_located((By.ID, "to"))
)

from_field.send_keys("East 2nd Street, 601")
to_field.send_keys("1300 1st St")

# Pausa para que puedas observar las direcciones ingresadas
time.sleep(5)

driver.quit()