import allure
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from locators import search_taxi_panel_locators as locators
from locators import finish_order_taxi_panel_locators as finish_locators

class SearchTaxiPanel(BasePage):
    @allure.step("Получаем заголовок окна поиска такси")
    def get_title_text(self) -> str:
        return self.get_text_from_element(locators.SEARCH_TAXI_TITLE_LOCATOR)

    @allure.step("Получаем текст кнопки 'Отменить'")
    def get_return_button_text(self) -> str:
        return self.get_text_from_element(locators.SEARCH_TAXI_RETURN_BUTTON_TEXT_LOCATOR)

    @allure.step("Получаем текст кнопки 'Детали'")
    def get_details_button_text(self) -> str:
        return self.get_text_from_element(locators.SEARCH_TAXI_DETAILS_BUTTON_TEXT_LOCATOR)

    @allure.step("Кликаем на кнопку 'Отменить'")
    def click_on_return_button(self):
        self.click_on_element(locators.SEARCH_TAXI_RETURN_BUTTON_LOCATOR)

    @allure.step("Кликаем на кнопку 'Детали'")
    def click_on_details_button(self):
        self.click_on_element(locators.SEARCH_TAXI_DETAILS_BUTTON_LOCATOR)

    @allure.step("Проверяем, что таймер отображается")
    def is_timer_visible(self):
        try:
            self.find_element_with_wait_visibility(locators.SEARCH_TAXI_TIMER_LOCATOR)
            return True
        except TimeoutException:
            return False
    @allure.step("Ждем, пока таймер закончит отсчет")
    def wait_for_zero_timer(self):
        self.wait_text_is_visible(locators.SEARCH_TAXI_TIMER_LOCATOR, "00:01")
        self.wait_change_of_element(locators.SEARCH_TAXI_TIMER_LOCATOR, "00:01")
