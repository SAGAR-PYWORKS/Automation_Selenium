from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)

driver.maximize_window()

driver.get("https://rahulshettyacademy.com/angularpractice/")

#ID, Xpath, CSSSelector, Classname, name, linkText
driver.find_element(By.NAME, "email").send_keys("sagar.pyworks@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("12345")
driver.find_element(By.NAME, "name").send_keys("Sagar Nayak")
driver.find_element(By.CLASS_NAME, "form-check-input").click()

# FOR Xpath - //tagname[@attribute = 'value'] -> //input[@type = 'submit']
driver.find_element(By.XPATH, "//input[@type = 'submit']").click()

#CSS-SELECTOR-> tagname[attribute = 'value']
driver.find_element(By.CSS_SELECTOR, "input[name = 'name']").send_keys("SARIKA NAYAK")

message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)

dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_index(0)
dropdown.select_by_visible_text("Male")


#IF THERE IS VALUE Attribute use this
# dropdown.select_by_value()
# #assertion
# assert "Success" in message

driver.forward()

driver.get("https://rahulshettyacademy.com/loginpagePractise")

driver.find_element(By.XPATH, "//form/div[2]/input").send_keys("SAGAR NAYAK")

