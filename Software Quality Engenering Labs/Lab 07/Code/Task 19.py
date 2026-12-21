from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

time.sleep(3)

# Find submit button
submit_btn = driver.find_element(By.ID, "submit")

# Submit form without filling required fields
driver.execute_script("arguments[0].click();", submit_btn)

time.sleep(2)

# Check first name field
first_name = driver.find_element(By.ID, "firstName")

# Get border color
border_color = first_name.value_of_css_property("border-color")

print("First Name Border Color:", border_color)

# Check validation state
validity = driver.execute_script(
    "return arguments[0].validity.valid;", first_name
)

print("First Name Valid:", validity)

# Screenshot evidence
driver.save_screenshot("task19_validation.png")

driver.quit()