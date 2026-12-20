from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://cnt-3adfc9bc-0f11-40e9-8d9c-eba01d896f97.containerhub.tripleten-services.com/")

wait = WebDriverWait(driver, 10)

text_from = "1300 1st St"
text_to = "East 2nd Street, 601"

from_field = wait.until(
    EC.visibility_of_element_located((By.ID, "from"))
)
to_field = wait.until(
    EC.visibility_of_element_located((By.ID, "to"))
)

from_field.send_keys(text_from)
to_field.send_keys(text_to)

wait.until(
    EC.visibility_of_element_located(
        (By.CLASS_NAME, "modes-container")
    )
)

#Seleccion y assert modo Personal
personal_mode_selection = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH,"//div[@class='mode' and text()='Personal']")
    )
)
personal_mode_selection.click()

active_mode = wait.until(
    EC.visibility_of_element_located((By.XPATH, "//div[@class='mode active' and text()='Personal']"))
)
assert active_mode.text == "Personal"

#Comprobación valor actual de los campos Desde y Hasta

current_text_from = from_field.get_property("value")
current_text_to = to_field.get_property("value")

assert current_text_from == text_from
assert current_text_to == text_to

driver.quit()