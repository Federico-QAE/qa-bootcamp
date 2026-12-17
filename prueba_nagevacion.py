from selenium import webdriver
from selenium.webdriver.common.by import By

print("1. Iniciando programa", flush=True)

driver = webdriver.Chrome()
print("2. Chrome iniciado", flush=True)

driver.get("https://cnt-c1883c72-7857-4bd0-9417-d68e5a4522cf.containerhub.tripleten-services.com/?lng=es")
print("3. Navegación completada", flush=True)

print("4. URL actual:", driver.current_url)
print("5. Título de la página:", driver.title)

input("Presiona Enter para buscar los elementos...")

from_field = driver.find_element(By.CSS_SELECTOR, "#from")
print("6. Campo desde encontrado")

modes = driver.find_elements(By.CSS_SELECTOR, ".mode")
print("7. Opciones de modo encontradas:", len(modes))

input("Presiona Enter para cerrar el navegador...")

driver.quit()