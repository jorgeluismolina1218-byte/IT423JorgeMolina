from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.amazon.com")
driver.find_element(By.ID, "twotabsearchtextbox").send_keys("laptop")
driver.find_element(By.ID, "nav-search-submit-button").click()
assert "laptop" in driver.title
driver.quit()
