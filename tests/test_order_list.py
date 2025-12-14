import allure

from methods.orders_methods import OrdersMethods


class TestOrderList:

    @allure.title("Тест получение списка заказов")
    def test_get_list_order(self):
        response = OrdersMethods.get_orders()
        result = response.json()
        assert response.status_code == 200
        assert len(result["orders"]) >= 0
