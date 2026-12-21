
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://demoqa.com/checkbox")

checkbox = driver.find_element(By.XPATH, "//label[@for='tree-node-home']")

# Initial state
check = driver.find_element(By.ID, "tree-node-home")
initial_state = check.is_selected()

print("Initial State:", initial_state)

checkbox.click()

check = driver.find_element(By.ID, "tree-node-home")
print("After First Click:", check.is_selected())

checkbox.click()

check = driver.find_element(By.ID, "tree-node-home")
print("After Second Click:", check.is_selected())

driver.quit()