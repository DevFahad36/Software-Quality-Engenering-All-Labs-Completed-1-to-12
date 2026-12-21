
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_tables.asp")

cell = driver.find_element(
    By.XPATH,
    "//table[@id='customers']/tbody/tr[3]/td[2]"
)

print("Table Cell:", cell.text)

driver.quit()