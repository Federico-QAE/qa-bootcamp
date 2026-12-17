import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("google.com")
time.sleep(5)
current_url = driver.current_url
assert current_url in "google.com"

driver.quit()