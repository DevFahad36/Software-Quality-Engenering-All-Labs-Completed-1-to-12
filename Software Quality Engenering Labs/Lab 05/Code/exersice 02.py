
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    # Wait for button to become clickable
    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    btn.click()

    print("Button clicked successfully")

    # Wait for color change element
    elem = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    print("Color Change Element:", elem.text)

finally:
    driver.quit()