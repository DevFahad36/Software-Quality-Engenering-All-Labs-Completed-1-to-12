
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://demoqa.com/login")

# By ID
user1 = driver.find_element(By.ID, "userName")
print("Username found by ID")

# By Name
user2 = driver.find_element(By.NAME, "userName")
print("Username found by Name")

# By CSS Selector
user3 = driver.find_element(By.CSS_SELECTOR, "#userName")
print("Username found by CSS")

driver.quit()