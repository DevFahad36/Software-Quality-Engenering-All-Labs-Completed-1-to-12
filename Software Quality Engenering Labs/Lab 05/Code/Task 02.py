
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    # Implicit Wait
    driver.get("https://demoqa.com/dynamic-properties")

    driver.implicitly_wait(10)

    start = time.time()

    btn = driver.find_element(By.ID, "enableAfter")

    end = time.time()

    print("Implicit Wait Button:", btn.text)
    print("Implicit Wait Time:", round(end - start, 2), "seconds")

    # Explicit Wait
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    start = time.time()

    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    end = time.time()

    print("Explicit Wait Button:", btn.text)
    print("Explicit Wait Time:", round(end - start, 2), "seconds")

finally:
    driver.quit()