from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.python.org")

time.sleep(3)

# Locate header section
header = driver.find_element(By.TAG_NAME, "header")

# Capture header screenshot
header.screenshot("header_screenshot.png")

print("Header screenshot saved successfully")

driver.quit()