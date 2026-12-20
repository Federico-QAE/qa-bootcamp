import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

expected_mode = "Flash"

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://cnt-7487d8aa-f96e-4bee-b9c5-449743321636.containerhub.tripleten-services.com/")

wait = WebDriverWait(driver, 10)

from_field = wait.until(
    EC.visibility_of_element_located((By.ID, "from"))
)
to_field = wait.until(
    EC.visibility_of_element_located((By.ID, "to"))
)

from_field.send_keys("East 2nd Street, 601")
to_field.send_keys("1300 1st St")

wait.until(
    EC.visibility_of_element_located(
        (By.CLASS_NAME, "modes-container")
    )
)

# Localiza el modo seleccionado
active_mode = driver.find_element(By.XPATH,"//div[@class='mode active']")

# Lee su texto visible
mode_text = active_mode.text

assert mode_text == expected_mode
print("Modo seleccionado:", mode_text)

driver.quit()