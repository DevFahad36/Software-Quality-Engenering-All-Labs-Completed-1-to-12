
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    # Simple Alert
    driver.find_element(By.ID, "alertButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    alert = driver.switch_to.alert
    print("Simple Alert:", alert.text)
    alert.accept()

    # Confirm Dialog
    driver.find_element(By.ID, "confirmButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    confirm = driver.switch_to.alert
    print("Confirm Message:", confirm.text)
    confirm.dismiss()

    result = driver.find_element(By.ID, "confirmResult")
    print("Confirm Result:", result.text)

    # Prompt Dialog
    driver.find_element(By.ID, "promtButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    prompt = driver.switch_to.alert
    print("Prompt Message:", prompt.text)

    prompt.send_keys("Fahad Khalid")
    prompt.accept()

    result = driver.find_element(By.ID, "promptResult")
    print("Prompt Result:", result.text)

finally:
    driver.quit()