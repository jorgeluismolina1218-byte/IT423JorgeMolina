from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.amazon.com/gp/buy/spc/handlers/display.html")
assert "signin" in driver.current_url.lower()
driver.quit()
