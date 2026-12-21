

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    # Button becomes enabled after delay
    button1 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    button1.click()
    print("Enable After button clicked")

    # Wait for color change button to be visible
    button2 = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    print("Color Change Button:", button2.text)

    # Wait for button to become visible
    button3 = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )

    print("Visible After Button:", button3.text)

finally:
    driver.quit()