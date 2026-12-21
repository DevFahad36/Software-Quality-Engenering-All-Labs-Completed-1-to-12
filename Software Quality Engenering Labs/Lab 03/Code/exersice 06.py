
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select")

driver.switch_to.frame("iframeResult")

dropdown = driver.find_element(By.ID, "cars")
select = Select(dropdown)

# Select by visible text
select.select_by_visible_text("Volvo")
print("Selected:", select.first_selected_option.text)

# Select by index
select.select_by_index(1)
print("Selected:", select.first_selected_option.text)

# Select by value
select.select_by_value("opel")
print("Selected:", select.first_selected_option.text)

driver.quit()