from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.amazon.com/gp/cart/view.html")
assert driver.current_url is not None
driver.quit()
