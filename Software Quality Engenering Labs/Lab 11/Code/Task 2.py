
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://example.com/register")

    driver.find_element(
        By.ID, "name"
    ).send_keys("Fahad Khalid")

    driver.find_element(
        By.ID, "email"
    ).send_keys("fahad@example.com")

    driver.find_element(
        By.ID, "phone"
    ).send_keys("03001234567")

    driver.find_element(
        By.ID, "password"
    ).send_keys("Fahad123@")

    driver.find_element(
        By.ID, "confirmPassword"
    ).send_keys("Fahad123@")

    driver.find_element(
        By.ID, "terms"
    ).click()

    driver.find_element(
        By.ID, "register"
    ).click()

    print("Registration test executed.")

finally:
    driver.quit()
