from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.amazon.com/ap/signin")
driver.find_element(By.ID, "continue").click()
assert "Enter your email" in driver.page_source
driver.quit()
