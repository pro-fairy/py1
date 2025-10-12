import time
from pages.homepage import HomePage
from pages.product import ProductPage

def test_open_Site(driver):
    homepage = HomePage(driver)
    homepage.open()
    homepage.click_galaxy_s6()
    product_page = ProductPage(driver)
    product_page.check_title_is('Samsung galaxy s6')

def test_open_Site1(driver):
    homepage = HomePage(driver)
    homepage.open()
        # driver.get('https://www.demoblaze.com/index.html')
    homepage.click_monitor()
        #main_page1 = driver.find_element(By.XPATH, value='/html/body/div[5]/div/div[1]/div/a[4]')
        #main_page1.click()
    time.sleep(2)
        #monitors = driver.find_elements(By.CSS_SELECTOR, value='.card')
        #assert len(monitors) == 2
    homepage.check_products_count(2)
