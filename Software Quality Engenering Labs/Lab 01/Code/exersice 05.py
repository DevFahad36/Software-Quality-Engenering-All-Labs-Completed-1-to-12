
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.python.org")

title_before = driver.title

driver.refresh()

title_after = driver.title

print("Before Refresh:", title_before)
print("After Refresh:", title_after)

if title_before == title_after:
    print("Title remained the same")
else:
    print("Title changed")

driver.quit()