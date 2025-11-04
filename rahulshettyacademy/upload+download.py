from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from MyModule import My_Cust_module
import openpyxl

file_path = "C:/Users/ASUS/Downloads/download.xlsx"
fruit_name = "Apple"
driver = My_Cust_module.fun3()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")
driver.maximize_window()


driver.find_element(By.ID,"downloadButton").click()

#edit the xlsx file and upload
file_input = driver.find_element(By.CSS_SELECTOR,"input[type= 'file']")
file_input.send_keys(file_path)

wait = WebDriverWait(driver, 5)
toast_locator = (By.CSS_SELECTOR, ".Toastify__toast-body div:nth-child(2)")
wait.until(expected_conditions.visibility_of_element_located(toast_locator))
print(driver.find_element(toast_locator).text)
priceColumn = driver.find_element(By.XPATH,"//div[text() = 'price']").get_attribute("data-column-id")
actual_price = driver.find_element(By.XPATH,"//div[text() = '"+fruit_name+"']/parent::div/parent::div/div[@id='cell-"+priceColumn+"-undefined']").text
print(actual_price)