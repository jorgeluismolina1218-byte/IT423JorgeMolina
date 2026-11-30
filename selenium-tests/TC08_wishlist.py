from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.amazon.com")
assert driver.title is not None
driver.quit()
