from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def test_login_and_dashboard():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    driver.get("http://127.0.0.1:5500/frontend/index.html")

    wait = WebDriverWait(driver, 10)

    wait.until(EC.visibility_of_element_located((By.ID, "username")))

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("admin123")
    driver.find_element(By.ID, "loginBtn").click()

    result = wait.until(
        EC.visibility_of_element_located((By.ID, "result"))
    ).text
    assert "Login successful" in result

    driver.find_element(By.ID, "dashboardBtn").click()

    alert = wait.until(EC.alert_is_present())
    assert "Welcome admin" in alert.text
    alert.accept()

    driver.quit()
