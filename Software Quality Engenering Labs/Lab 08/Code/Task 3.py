
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginTests(unittest.TestCase):

    test_data = [
        ("tomsmith", "SuperSecretPassword!", True),
        ("tomsmith", "wrongpassword", False),
        ("wronguser", "wrongpassword", False),
        ("", "SuperSecretPassword!", False),
        ("tomsmith", "", False)
    ]

    def test_login(self):

        for username, password, expected in self.test_data:

            driver = webdriver.Chrome()

            try:
                driver.get(
                    "https://the-internet.herokuapp.com/login"
                )

                driver.find_element(
                    By.ID, "username"
                ).send_keys(username)

                driver.find_element(
                    By.ID, "password"
                ).send_keys(password)

                driver.find_element(
                    By.CSS_SELECTOR,
                    "button[type='submit']"
                ).click()

                result = WebDriverWait(driver, 10).until(
                    EC.visibility_of_element_located(
                        (By.ID, "flash")
                    )
                )

                actual = "You logged into" in result.text

                self.assertEqual(actual, expected)

                print(
                    username,
                    "Expected:", expected,
                    "Actual:", actual
                )

            finally:
                driver.quit()


if __name__ == "__main__":
    unittest.main()
