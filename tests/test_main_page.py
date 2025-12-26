import pytest
import allure

from pages.main_page import MainPage
from data import (
    FIRST_ADDRESS, SECOND_ADDRESS,
    DESCRIPTION_FOR_IDENTICAL_ADDRESSES, DURATION_FOR_IDENTICAL_ADDRESSES,
    TEXT_FROM_TAB_OPTIMAL, TEXT_FROM_TAB_FAST,
    TEXT_GET_TAXI_BUTTON, TEXT_GET_DRIVE_BUTTON,
)


@allure.feature("Маршруты")
class TestMainPage:
    @allure.title("Отрисовка маршрута: на карте отображаются точки начала и конца маршрута")
    def test_enter_two_addresses_shows_two_points_on_map(self, main_page):
        page = main_page
        page.fill_start_address_field(FIRST_ADDRESS)
        page.fill_end_address_field(SECOND_ADDRESS)

        points = page.get_list_of_travel_points()
        assert len(points) == 2, "На карте должны быть 2 точки маршрута"

    @allure.title("При вводе двух адресов появляется панель выбора маршрута")
    def test_enter_two_addresses_shows_choose_route_panel(self, main_page):
        page = main_page
        page.fill_start_address_field(SECOND_ADDRESS)
        page.fill_end_address_field(FIRST_ADDRESS)

        assert page.is_choose_route_panel_visible(), "Панель выбора маршрута должна отображаться"

    @allure.title("Одинаковые адреса: отображается бесплатный маршрут и 0 минут")
    def test_enter_identical_addresses_shows_free_zero_time(self, main_page):
        page = main_page
        page.fill_start_address_field(FIRST_ADDRESS)
        page.fill_end_address_field(FIRST_ADDRESS)

        assert page.get_text_from_route_description() == DESCRIPTION_FOR_IDENTICAL_ADDRESSES
        assert page.get_text_from_route_duration() == DURATION_FOR_IDENTICAL_ADDRESSES

    @allure.title("Оптимальный/Быстрый: меняется активный таб и пересчитываются параметры")
    @allure.description("Проверяем смену активного таба и изменение времени/стоимости")
    @pytest.mark.parametrize(
        "click_tab, expected_tab",
        [
            (MainPage.click_on_tab_optimal, TEXT_FROM_TAB_OPTIMAL),
            (MainPage.click_on_tab_fast, TEXT_FROM_TAB_FAST),
        ],
        ids=["optimal", "fast"],
    )
    def test_switch_optimal_fast_recalculates(self, main_page_option_bike, click_tab, expected_tab):
        page = main_page_option_bike

        old_duration = page.get_text_from_route_duration()
        old_description = page.get_text_from_route_description()

        click_tab(page)

        assert page.get_text_from_active_tab() == expected_tab
        assert (
            page.get_text_from_route_duration() != old_duration
            or page.get_text_from_route_description() != old_description
        ), "Должны пересчитаться время и/или стоимость"

    @allure.title("Свой: становятся доступны типы передвижения")
    def test_switch_to_self_enables_move_types(self, main_page_with_addresses):
        page = main_page_with_addresses
        page.click_on_tab_self()
        assert page.is_all_options_available(), "Должны стать доступны типы передвижения"

    @allure.title("Быстрый: отображается кнопка 'Вызвать такси'")
    def test_fast_tab_shows_get_taxi_button(self, main_page_with_addresses):
        page = main_page_with_addresses
        page.click_on_tab_fast()
        assert page.get_text_from_choose_route_panel_button() == TEXT_GET_TAXI_BUTTON

    @allure.title("Свой + Драйв: отображается кнопка 'Забронировать'")
    def test_self_drive_shows_get_drive_button(self, main_page_with_addresses):
        page = main_page_with_addresses
        page.click_on_tab_self()
        page.click_on_drive_option()
        assert page.get_text_from_choose_route_panel_button() == TEXT_GET_DRIVE_BUTTON
