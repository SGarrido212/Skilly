from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 1. Inicializar Chrome (Selenium Manager gestiona el driver automáticamente)
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    # 2. Abrir página de login de Skilly (ajusta el prefijo si en tu urls.py raíz es /users/login/)
    driver.get("http://127.0.0.1:8000/users/login/")

    # 3. Esperar campos y enviar credenciales
    campo_usuario = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    campo_password = driver.find_element(By.NAME, "password")

    campo_usuario.clear()
    campo_usuario.send_keys("prueba123")
    campo_password.clear()
    campo_password.send_keys("sgarrido668")

    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()

    # 4. Verificar que salió de /login/ y cargó la vista autenticada
    wait.until(lambda d: "/login/" not in d.current_url)
    print("Login exitoso. URL actual:", driver.current_url)

    # 5. Navegar a otra ruta protegida (ej. dashboard o perfil)
    driver.get("http://127.0.0.1:8000/dashboard/")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    assert "/login/" not in driver.current_url, "Error: redirigió de vuelta al login"
    print("Acceso a dashboard verificado correctamente.")
    from selenium.webdriver.support.ui import Select
    
    # 6. Ir al Panel Profesional
    driver.get("http://127.0.0.1:8000/users/dashboard/pro/")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    assert "/login/" not in driver.current_url, "Error: sin acceso a panel pro"
    print("Panel Pro cargado correctamente.")

    # 7. Ir a crear servicio
    driver.get("http://127.0.0.1:8000/services/create/")
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "form")))

    # 8. Seleccionar categoría (Select de Django para ForeignKey Category)
    select_categoria = Select(driver.find_element(By.NAME, "category"))
    select_categoria.select_by_index(1)  # Selecciona la primera categoría real (índice 0 suele ser "---------")

    # 9. Rellenar los campos según los atributos exactos de tu modelo Service
    driver.find_element(By.NAME, "title").send_keys("API en Django - Prueba E2E")
    driver.find_element(By.NAME, "description").send_keys("Backend completo con pruebas automatizadas")
    driver.find_element(By.NAME, "deliverables").send_keys("Código fuente y documentación")
    driver.find_element(By.NAME, "estimated_duration").send_keys("3 días hábiles")
    driver.find_element(By.NAME, "price").send_keys("45000")

    # Si tu formulario incluye el checkbox is_active y no viene marcado por defecto:
    checkboxes_activo = driver.find_elements(By.NAME, "is_active")
    if checkboxes_activo and not checkboxes_activo[0].is_selected():
        checkboxes_activo[0].click()

    # 10. Enviar formulario
    driver.find_element(By.CSS_SELECTOR, 'form button[type="submit"]').click()

    # 11. Verificar que redirigió fuera de /services/create/ sin errores
    wait.until(lambda d: d.current_url != "http://127.0.0.1:8000/services/create/")
    print("Servicio publicado exitosamente. URL actual:", driver.current_url)

finally:
    driver.quit()