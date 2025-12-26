from selenium.common import ElementClickInterceptedException
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def click_on_element_without_locator(element):
        element.click()
    
    def find_element_with_wait_visibility(self, locator):
        return WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(locator))

    def find_element_with_wait_clickable(self, locator):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(locator))

    def click_on_element(self, locator):
        element = self.find_element_with_wait_clickable(locator)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def get_text_from_element(self, locator):
        return self.find_element_with_wait_visibility(locator).text

    def fill_text_to_field(self, locator, text):
        self.find_element_with_wait_clickable(locator).send_keys(text)

    def is_element_visible(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_element_invisible(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def get_list_of_elements(self, locator):
        self.find_element_with_wait_visibility(locator)
        return self.driver.find_elements(*locator)

    def wait_change_of_element(self, locator, text_must_change):
        self.find_element_with_wait_visibility(locator)
        WebDriverWait(self.driver, 10).until_not(EC.text_to_be_present_in_element(locator, str(text_must_change)))

    def wait_text_is_visible(self, locator, text_must_visible):
        WebDriverWait(self.driver, 45).until(EC.text_to_be_present_in_element(locator, text_must_visible))

    def focus_on_element(self, locator):
        element = self.find_element_with_wait_visibility(locator)
        ActionChains(self.driver).move_to_element(element).perform()

    def move_to_down_in_container(self, container_element):
        self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", container_element)

    @staticmethod
    def get_text_from_element_without_locator(element):
        return element.text

    def is_element_not_disable(self, locator):
        element = self.find_element_with_wait_visibility(locator)
        classes = element.get_attribute("class") or ""
        return "disabled" not in classes