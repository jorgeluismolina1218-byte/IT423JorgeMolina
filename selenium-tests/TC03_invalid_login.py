from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.amazon.com/ap/signin")
driver.find_element(By.ID, "ap_email").send_keys("fake@email.com")
driver.find_element(By.ID, "continue").click()
time.sleep(2)
assert "problem" in driver.page_source
driver.quit()
