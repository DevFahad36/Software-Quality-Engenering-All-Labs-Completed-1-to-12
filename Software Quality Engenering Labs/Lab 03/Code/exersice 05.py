
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://demoqa.com/radio-button")

# Select Yes
driver.find_element(By.XPATH, "//label[@for='yesRadio']").click()

yes = driver.find_element(By.ID, "yesRadio")
print("Yes Selected:", yes.is_selected())

# Select Impressive
driver.find_element(By.XPATH, "//label[@for='impressiveRadio']").click()

impressive = driver.find_element(By.ID, "impressiveRadio")
print("Impressive Selected:", impressive.is_selected())

print("Only one radio button can be selected in this group.")

driver.quit()