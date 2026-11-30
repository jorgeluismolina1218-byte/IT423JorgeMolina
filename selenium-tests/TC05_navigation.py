from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.amazon.com")
driver.find_element(By.LINK_TEXT, "Today's Deals").click()
time.sleep(2)
assert "deals" in driver.current_url.lower()
driver.quit()
