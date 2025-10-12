from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.close()

def test_open_SC(driver):
    driver.get("https://test-sc-kz.dengi-market.kz/index.php/interface/dashboard/index")
    cashier_customers = driver.find_element(By.XPATH, value='//*[@id="sidebar"]/ul/li[11]/ul/li[7]/ul/li[2]/a')
    cashier_customers.click()
    title = driver.find_element(By.XPATH, value='//*[@id="main-container"]/div[2]/div/div[2]/div[1]/h1')
    assert title.text == 'Список клиентов'

