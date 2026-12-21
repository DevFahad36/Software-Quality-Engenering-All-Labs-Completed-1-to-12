import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        # Check page title
        self.assertIn("Google", self.driver.title)

    def tearDown(self):

        outcome = self._outcome
        result = outcome.result

        failed = any(
            test is self
            for test, error in result.failures + result.errors
        )

        if failed:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            filename = f"failure_{timestamp}.png"

            self.driver.save_screenshot(filename)

            print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()