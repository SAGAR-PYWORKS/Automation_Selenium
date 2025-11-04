from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
import time
from MyModule import My_Cust_module

driver = My_Cust_module.fun3()  # store the returned driver
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")

driver.maximize_window()
country_list = []
# implicitly_wait = WebDriverWait(driver, 10)
driver.find_element(By.ID,"autosuggest").send_keys("ind")
time.sleep(2)
countries = driver.find_elements(By.CSS_SELECTOR,"li[class ='ui-menu-item'] a")
print(len(countries))
# print(countries)

for item in countries:
    country_list.append(item.text)
driver.close()

print(country_list)