import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- Setup Chrome ---
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)

driver.get("https://www.flipkart.com/account/login?ret=/")
driver.maximize_window()
wait = WebDriverWait(driver, 20)

# --- Enter Mobile Number ---
mobile_number = "9114131258"   # Replace with test number

# Wait for input box to appear
mobile_input = wait.until(
    EC.presence_of_element_located((By.XPATH, "(//input[@type='text'])[1]"))
)
mobile_input.send_keys(mobile_number)
time.sleep(1)

# --- Click Request OTP button ---
request_otp_btn = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Request OTP']"))
)
request_otp_btn.click()

print("📩 OTP requested. Waiting for auto-login or manual input...")

# --- Wait for page to auto-login ---
try:
    wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@title='Search for Products, Brands and More']"))
    )
    print("✅ Login successful via OTP auto-complete!")
except:
    print("⚠️ OTP auto-complete did not trigger; please enter manually.")

# --- Optional: Close driver ---
time.sleep(3)
driver.quit()
