from pytest_selenium import driver
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    BASE_URL = "https://www.qa-practice.com"
    PAGE_URL = ""

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.BASE_URL+self.PAGE_URL)

    def find(self, locator:tuple[str, str]):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator: tuple[str, str]):
        self.wait.until(EC.element_to_be_clickable(locator)).click()