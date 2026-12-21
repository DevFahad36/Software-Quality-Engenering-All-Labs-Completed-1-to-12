from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

websites = [
    "https://www.wikipedia.org",
    "https://www.google.com",
    "https://www.python.org"
]

for i, website in enumerate(websites, start=1):
    driver.get(website)
    time.sleep(3)

    driver.save_screenshot(f"website_{i}.png")
    print(f"Screenshot {i} saved successfully")

driver.quit()