from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# ------------------- Setup -------------------
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)  # Keeps browser open after script
driver = webdriver.Chrome(options=options)

# Maximize window
driver.maximize_window()

# ------------------- Open Flipkart -------------------
driver.get("https://www.flipkart.com/")

# ------------------- Handle Login Popup -------------------
try:
    # Close login popup if it appears
    close_login_btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'✕')]"))
    )
    close_login_btn.click()
except:
    print("Login popup not displayed")

# ------------------- Search for Product -------------------
search_box = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "q"))
)
search_box.send_keys("laptop")
search_box.send_keys(Keys.RETURN)

# ------------------- Select First Laptop -------------------
first_product = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "(//a[contains(@href,'/p/')])[1]"))
)
first_product.click()

# ------------------- Switch to Product Tab -------------------
driver.switch_to.window(driver.window_handles[1])

# ------------------- Add to Cart -------------------
add_to_cart_btn = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Add to Cart')]"))
)
add_to_cart_btn.click()

print("Product added to cart successfully!")

# Pause to see the cart
time.sleep(5)

# ------------------- Close Browser -------------------
driver.quit()
