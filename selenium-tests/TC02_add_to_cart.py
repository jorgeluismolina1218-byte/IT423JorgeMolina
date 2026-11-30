from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.amazon.com")
driver.find_element(By.ID, "twotabsearchtextbox").send_keys("headphones")
driver.find_element(By.ID, "nav-search-submit-button").click()
time.sleep(2)
driver.find_elements(By.CSS_SELECTOR, "h2 a")[0].click()
time.sleep(2)
driver.find_element(By.ID, "add-to-cart-button").click()
time.sleep(2)
assert "Added to Cart" in driver.page_source
driver.quit()
