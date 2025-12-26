import allure

from data import SEARCH_TAXI_TITLE_TEXT, SEARCH_TAXI_DETAILS_BUTTON_TEXT, SEARCH_TAXI_RETURN_BUTTON_TEXT, FINISH_ORDER_TAXI_TITLE_TEXT
from pages.search_taxi_panel import SearchTaxiPanel
from pages.finish_order_taxi_panel import FinishOrderTaxiPanel


@allure.feature("Заказ Такси")
@allure.story("Окно ожидания машины")
class TestSearchTaxiPanel:
    @allure.title("После заказа открывается окно ожидания машины")
    def test_click_order_opens_waiting_taxi_window(self, search_taxi_panel):
        page = search_taxi_panel
        assert page.get_title_text() == SEARCH_TAXI_TITLE_TEXT

    @allure.title("Элементы окна ожидания машины соответствуют ТЗ")
    def test_search_taxi_panel_elements_visible_and_has_expected_texts(self, search_taxi_panel):
        page = search_taxi_panel

        assert page.get_title_text() == SEARCH_TAXI_TITLE_TEXT
        assert page.is_timer_visible(), "Таймер должен отображаться"
        assert page.get_return_button_text() == SEARCH_TAXI_RETURN_BUTTON_TEXT
        assert page.get_details_button_text() == SEARCH_TAXI_DETAILS_BUTTON_TEXT

    @allure.title("После окончания таймера отображается окно совершенного заказа")
    def test_timer_end_opens_finish_order_window(self, search_taxi_panel):
        page = search_taxi_panel
        page.wait_for_zero_timer()
        finish_page = FinishOrderTaxiPanel(page.driver)
        assert FINISH_ORDER_TAXI_TITLE_TEXT in finish_page.get_title_text()
