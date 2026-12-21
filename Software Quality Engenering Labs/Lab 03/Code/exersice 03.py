
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")

# First Name
driver.find_element(By.ID, "firstName").send_keys("Fahad")

# Last Name
driver.find_element(By.ID, "lastName").send_keys("Khalid")

# Email
driver.find_element(By.ID, "userEmail").send_keys("fahad@example.com")

# Gender
driver.find_element(By.XPATH, "//label[text()='Male']").click()

# Mobile Number
driver.find_element(By.ID, "userNumber").send_keys("03001234567")

print("First Name: Fahad")
print("Last Name: Khalid")
print("Email: fahad@example.com")
print("Gender: Male")
print("Mobile: 03001234567")

time.sleep(2)

driver.quit()