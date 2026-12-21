from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

html = """
<html>
<head>
    <title>Password Validation</title>
</head>
<body>

<h2>Registration Form</h2>

Password:
<input type="password" id="password"><br><br>

Confirm Password:
<input type="password" id="confirmPassword"><br><br>

<button id="submit">Register</button>

<p id="message"></p>

<script>

document.getElementById("submit").onclick = function() {

    var password = document.getElementById("password").value;
    var confirm = document.getElementById("confirmPassword").value;

    if(password !== confirm) {
        document.getElementById("confirmPassword")
        .setCustomValidity("Passwords do not match.");

        document.getElementById("confirmPassword").reportValidity();

        document.getElementById("message").innerHTML =
        "Error: Passwords do not match.";

    } else {
        document.getElementById("confirmPassword")
        .setCustomValidity("");

        document.getElementById("message").innerHTML =
        "Passwords matched successfully.";
    }
};

</script>

</body>
</html>
"""

driver.get("data:text/html;charset=utf-8," + html)

# Enter password
driver.find_element(By.ID, "password").send_keys("123456")

# Enter different confirmation password
driver.find_element(By.ID, "confirmPassword").send_keys("654321")

# Click register button
driver.find_element(By.ID, "submit").click()

time.sleep(2)

# Read error message
message = driver.find_element(By.ID, "message").text

print("Validation Result:", message)

# Screenshot
driver.save_screenshot("task21_password_validation.png")

driver.quit()