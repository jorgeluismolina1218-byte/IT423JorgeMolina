from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.amazon.com")
search = driver.find_element(By.ID, "twotabsearchtextbox")
search.send_keys("laptop")
driver.find_element(By.ID, "nav-search-submit-button").click()
time.sleep(3)
assert "laptop" in driver.title
driver.quit()
