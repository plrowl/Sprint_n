import pytest
import allure

from pages.get_taxi_panel import GetTaxiPanel
from data import (
    TARIFFS_INFO_WORK_TEXTS,
    TARIFFS_INFO_SLEEP_TEXTS,
    TARIFFS_INFO_HOLIDAY_TEXTS,
    TARIFFS_INFO_TALK_TEXTS,
    TARIFFS_INFO_GLAD_TEXTS,
    TARIFFS_INFO_GLAM_TEXTS,
    EXTRA_INFO_PHONE_FIELD_TEXT,
    EXTRA_INFO_PAYMENT_INFO_TEXT,
    EXTRA_INFO_COMMENT_FIELD_TEXT,
    EXTRA_INFO_EXTRA_WISHES_TEXT,
    EXTRA_INFO_GET_TAXI_BUTTON_TEXT,
)

BUG_TARIFF_DESCRIPTIONS_SWAPPED = "Баг: описания для тарифов Сонный и Разговорчивый перепутаны местами"


def _tariff_info_params():
    return [
        pytest.param(GetTaxiPanel.click_on_work_tariff, TARIFFS_INFO_WORK_TEXTS, id="work"),
        pytest.param(
            GetTaxiPanel.click_on_sleep_tariff,
            TARIFFS_INFO_SLEEP_TEXTS,
            marks=pytest.mark.xfail(reason=BUG_TARIFF_DESCRIPTIONS_SWAPPED),
            id="sleep_xfail",
        ),
        pytest.param(GetTaxiPanel.click_on_holiday_tariff, TARIFFS_INFO_HOLIDAY_TEXTS, id="holiday"),
        pytest.param(
            GetTaxiPanel.click_on_talk_tariff,
            TARIFFS_INFO_TALK_TEXTS,
            marks=pytest.mark.xfail(reason=BUG_TARIFF_DESCRIPTIONS_SWAPPED),
            id="talk_xfail",
        ),
        pytest.param(GetTaxiPanel.click_on_glad_tariff, TARIFFS_INFO_GLAD_TEXTS, id="glad"),
        pytest.param(GetTaxiPanel.click_on_glam_tariff, TARIFFS_INFO_GLAM_TEXTS, id="glam"),
    ]


@allure.feature("Заказ Такси")
@allure.story("Панель выбора тарифа")
class TestGetTaxiNamePage:
    @allure.title("Открывается форма заказа со всеми 6 тарифами по ТЗ")
    @allure.description("Проверяем: есть все нужные тарифы и нет лишних")
    def test_tariffs_list_matches_expected(self, get_taxi_panel):
        page = get_taxi_panel
        assert page.is_all_expected_tariffs_in_tariffs_names_list(), "Не все ожидаемые тарифы присутствуют"
        assert page.is_all_visible_tariffs_is_expected(), "Есть лишние тарифы (не по ТЗ)"

    @allure.title("В списке тарифов по умолчанию один тариф — активный")
    def test_tariffs_list_has_active_tariff(self, get_taxi_panel):
        page = get_taxi_panel
        assert page.is_active_tariff_in_tariff_names_list(), "Должен быть один активный тариф по умолчанию"

    @allure.title("При наведении на i отображается подсказка с информацией о тарифе")
    def test_hover_info_icon_shows_info_panel(self, get_taxi_panel):
        page = get_taxi_panel
        page.focus_on_info_icon()
        assert page.is_info_panel_visible(), "Инфо-панель должна появляться при наведении на иконку i"

    @allure.title("Тексты инфо-панели соответствуют ТЗ (параметризация по тарифам)")
    @pytest.mark.parametrize("click_on_tariff_method, expected_texts", _tariff_info_params())
    def test_info_panel_texts_match_tz(self, get_taxi_panel, click_on_tariff_method, expected_texts):
        page = get_taxi_panel

        click_on_tariff_method(page)
        page.focus_on_info_icon()

        assert page.get_info_panel_title() == expected_texts["title"], "Заголовок подсказки тарифа не соответствует ТЗ"
        assert (
            page.get_info_panel_description() == expected_texts["description"]
        ), "Описание подсказки тарифа не соответствует ТЗ"

    @allure.title("Состав блока доп. информации к заказу соответствует ТЗ")
    @allure.description("Проверяем: Телефон, Способ оплаты, Комментарий водителю, Требования к заказу, кнопка")
    def test_extra_info_panel_fields_and_titles_match_tz(self, get_taxi_panel):
        page = get_taxi_panel

        assert page.get_text_from_extra_info_phone_field() == EXTRA_INFO_PHONE_FIELD_TEXT
        assert page.get_text_from_extra_info_payment_field() == EXTRA_INFO_PAYMENT_INFO_TEXT
        assert page.get_text_from_extra_info_comment_field() == EXTRA_INFO_COMMENT_FIELD_TEXT
        assert page.get_text_from_extra_info_extra_wishes_field() == EXTRA_INFO_EXTRA_WISHES_TEXT
        assert page.get_text_from_extra_info_get_taxi_button() == EXTRA_INFO_GET_TAXI_BUTTON_TEXT
