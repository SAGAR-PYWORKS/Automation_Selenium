from selenium import webdriver
from selenium.webdriver.common.by import By
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("prefs", {
    "profile.default_content_setting_values.notifications": 2
})
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)

driver.maximize_window()

driver.get("https://www.yatra.com/")

driver.find_element(By.CSS_SELECTOR,"#mobile-number").send_keys("9114131258")
time.sleep(1)
driver.find_element(By.XPATH,"//button[normalize-space()='Login']").click()