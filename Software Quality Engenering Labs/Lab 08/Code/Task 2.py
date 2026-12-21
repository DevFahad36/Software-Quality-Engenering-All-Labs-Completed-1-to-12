
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/login")

    wait = WebDriverWait(driver, 10)

    for attempt in range(1, 6):

        username = driver.find_element(By.ID, "username")
        password = driver.find_element(By.ID, "password")

        username.clear()
        password.clear()

        username.send_keys("tomsmith")
        password.send_keys("wrongpassword")

        driver.find_element(
            By.CSS_SELECTOR, "button[type='submit']"
        ).click()

        result = wait.until(
            EC.visibility_of_element_located((By.ID, "flash"))
        )

        print("Attempt:", attempt)
        print("Result:", result.text)

    print("Expected requirement: Account should be locked after 5 failures.")

finally:
    driver.quit()
