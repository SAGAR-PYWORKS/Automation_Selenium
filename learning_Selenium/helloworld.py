import time
from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)



c_driver = webdriver.Chrome(opts)
c_driver.get("https://www.python.org")
c_driver.maximize_window()
time.sleep(2)

c_driver.get("https://www.brillio.com/")
time.sleep(2)


# print("GOING BACK TO PREV PAGE")
# c_driver.back()
# time.sleep(2)
#
#
# print("GOING BACK TO NEXT PAGE")
# c_driver.forward()
#
# c_driver.refresh()

# print(c_driver.current_url)
# print(c_driver.title)
# print(c_driver.name)sdq
# print(c_driver.page_source)

c_driver.save_screenshot('new.png')
c_driver.save_screenshot(r'E:\image\new.png')