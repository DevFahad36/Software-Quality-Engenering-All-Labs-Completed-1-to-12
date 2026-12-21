from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

time.sleep(3)

# Find phone number field
phone = driver.find_element(By.ID, "userNumber")

# Enter alphabetical characters
phone.send_keys("ABCXYZ")

time.sleep(2)

# Get entered value
entered_value = phone.get_attribute("value")

print("Entered Phone Number:", entered_value)

# Check whether alphabets were accepted
if any(char.isalpha() for char in entered_value):
    print("Test Failed: Alphabetic characters were accepted.")
else:
    print("Test Passed: Alphabetic characters were rejected.")

driver.save_screenshot("task20_phone_validation.png")

driver.quit()