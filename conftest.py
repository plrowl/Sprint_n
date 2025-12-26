import allure
import pytest
from selenium import webdriver

from data import BASE_URL, FIRST_ADDRESS, SECOND_ADDRESS
from pages.main_page import MainPage
from pages.get_taxi_panel import GetTaxiPanel
from pages.search_taxi_panel import SearchTaxiPanel
from pages.finish_order_taxi_panel import FinishOrderTaxiPanel


@allure.title("Открываем главную страницу")
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    yield driver
    driver.quit()


@allure.title("Главная страница")
@pytest.fixture
def main_page(driver):
    return MainPage(driver)


@allure.title("Главная страница с введёнными адресами")
@pytest.fixture
def main_page_with_addresses(main_page):
    with allure.step("Вводим адрес начала маршрута"):
        main_page.fill_start_address_field(FIRST_ADDRESS)
    with allure.step("Вводим адрес конца маршрута"):
        main_page.fill_end_address_field(SECOND_ADDRESS)
    return main_page


@allure.title("Маршрут 'Свой' + опция 'Велосипед'")
@pytest.fixture
def main_page_option_bike(main_page_with_addresses):
    with allure.step("Переключаемся на маршрут 'Свой'"):
        main_page_with_addresses.click_on_tab_self()
    with allure.step("Выбираем опцию 'Велосипед'"):
        main_page_with_addresses.click_on_bike_option()
    return main_page_with_addresses


@allure.title("Открыта панель выбора тарифа такси")
@pytest.fixture
def get_taxi_panel(main_page_with_addresses):
    with allure.step("Переключаемся на маршрут 'Быстрый'"):
        main_page_with_addresses.click_on_tab_fast()
    with allure.step("Нажимаем кнопку 'Вызвать такси'"):
        main_page_with_addresses.click_on_choose_route_panel_button()
    return GetTaxiPanel(main_page_with_addresses.driver)


@allure.title("Открыто окно поиска такси")
@pytest.fixture
def search_taxi_panel(get_taxi_panel):
    with allure.step("Выбираем тариф 'Рабочий'"):
        get_taxi_panel.click_on_work_tariff()

    with allure.step("Открываем блок 'Требования к заказу'"):
        get_taxi_panel.click_on_extra_wishes_title()

    with allure.step("Скроллим блок требований"):
        get_taxi_panel.scroll_down_extra_panel()

    with allure.step("Включаем опцию 'Столик для ноутбука'"):
        get_taxi_panel.click_on_extra_wishes_laptop_checkbox()

    with allure.step("Нажимаем 'Ввести номер и заказать'"):
        get_taxi_panel.click_on_extra_info_get_taxi_button()

    return SearchTaxiPanel(get_taxi_panel.driver)


@allure.title("Открыто окно завершения заказа + цена поездки (driver, price)")
@pytest.fixture
def finish_order_taxi_panel_with_price(get_taxi_panel):
    with allure.step("Выбираем тариф 'Рабочий' и запоминаем цену"):
        get_taxi_panel.click_on_work_tariff()
        price = get_taxi_panel.get_taxi_order_price()

    with allure.step("Нажимаем 'Ввести номер и заказать'"):
        get_taxi_panel.click_on_extra_info_get_taxi_button()

    with allure.step("Ждём завершения поиска машины"):
        SearchTaxiPanel(get_taxi_panel.driver).wait_for_zero_timer()

    with allure.step("Проверяем, что открылось окно завершения заказа"):
        FinishOrderTaxiPanel(get_taxi_panel.driver).is_driver_picture_visible()

    return get_taxi_panel.driver, price
