"""def fun1():
    print("sagar")

def fun2():
    print("Nayak")
"""



def fun3():
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.select import Select

    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=options)
    return driver

    driver.maximize_window()