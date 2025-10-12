from selenium.webdriver.common.by import By

class HomePage:

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get('https://www.demoblaze.com/index.html')

    def click_galaxy_s6(self):
        main_page = self.driver.find_element(By.XPATH, value='//*[@id="tbodyid"]/div[1]/div/div/h4/a')
        main_page.click()

    def click_monitor(self):
        main_page1 = self.driver.find_element(By.XPATH, value='/html/body/div[5]/div/div[1]/div/a[4]')
        main_page1.click()

    def check_products_count(self, count):
        monitors = self.driver.find_elements(By.CSS_SELECTOR, value='.card')
        assert len(monitors) == count