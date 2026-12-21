
from selenium import webdriver

driver = webdriver.Chrome()

driver.maximize_window()

driver.get("https://www.google.com")
print("First Title:", driver.title)
print("First URL:", driver.current_url)

driver.get("https://www.wikipedia.org")
print("Second Title:", driver.title)
print("Second URL:", driver.current_url)

driver.back()
print("After Back:", driver.title)

driver.forward()
print("After Forward:", driver.title)

driver.refresh()
print("After Refresh:", driver.title)

driver.quit()