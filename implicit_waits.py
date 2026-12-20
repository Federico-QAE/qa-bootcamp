from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.maximize_window()
driver.get("https://cnt-b3325f20-baa6-4d5a-9f36-3c87dc4fef46.containerhub.tripleten-services.com/")

from_field = driver.find_element(By.ID, "from")
to_field = driver.find_element(By.ID, "to")

driver.quit()