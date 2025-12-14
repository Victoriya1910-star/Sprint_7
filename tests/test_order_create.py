import pytest
import allure

from methods.orders_methods import OrdersMethods
from datetime import datetime, timedelta


class TestOrderCreate:

    @allure.title("Тест создание заказа с разной вариацией выбор цвета ")
    @pytest.mark.parametrize('color', [["BLACK"],["GREY"],["BLACK","GREY"]])
    def test_create_order_varios_color_success(self, color):

        delivery_date = (datetime.today() + timedelta(days=1)).strftime("%Y-%m-%d")
        response = OrdersMethods.create_order(
            first_name = "Vasilisa",
            last_name = "Prekrasnaia",
            address = "Sokolova, 25",
            metro_station = 4,
            phone = "+7 800 355 35 35",
            rent_time = 5,
            delivery_date = delivery_date ,
            comment = "Call me",
            color = color
        )
        result = response.json()
        assert response.status_code == 201
        assert isinstance(result["track"], int)
