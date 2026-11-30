from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.amazon.com")
long_text = "a" * 300
driver.find_element(By.ID, "twotabsearchtextbox").send_keys(long_text)
driver.find_element(By.ID, "nav-search-submit-button").click()
assert driver.current_url is not None
driver.quit()
