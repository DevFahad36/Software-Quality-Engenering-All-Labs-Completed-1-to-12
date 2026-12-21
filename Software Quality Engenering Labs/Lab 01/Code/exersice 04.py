
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")
driver.get("https://www.wikipedia.org")
driver.get("https://www.python.org")

driver.back()
driver.back()

print("After Back:", driver.title)

driver.forward()

print("After Forward:", driver.title)

driver.quit()