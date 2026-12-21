
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.wikipedia.org")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.python.org")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.back()
driver.back()

print("After Back:", driver.title)

driver.forward()
print("After Forward:", driver.title)

driver.quit()
