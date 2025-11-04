from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)

driver.maximize_window()

driver.get("https://rahulshettyacademy.com/client/")

driver.find_element(By.LINK_TEXT,"Forgot password?").click()
driver.find_element(By.CSS_SELECTOR,"input[type='email']").send_keys("sagar.pyworks@gmail.com")
driver.find_element(By.XPATH,"//input[@id='userPassword']").send_keys("12345")
driver.find_element(By.XPATH,"//input[@id='confirmPassword']").send_keys("12345")
driver.find_element(By.XPATH,"//button[@type='submit']").click()



#if no attribute is unique PARENT TO CHILD TRAVERSE
#for xpath - //form/div[1]/input for cssselector- form div:nth-child(2) input
#for anchor tag - //button[type()='Save New Password'] line 12
