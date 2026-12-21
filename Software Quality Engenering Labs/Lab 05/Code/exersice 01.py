
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.implicitly_wait(10)

    driver.get("https://demoqa.com/dynamic-properties")

    btn = driver.find_element(By.ID, "enableAfter")

    print("Button Text:", btn.text)

finally:
    driver.quit()