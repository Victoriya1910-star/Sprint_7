import requests
import allure

from url import Url


class OrdersMethods:

    @staticmethod
    @allure.step("Создание заказа")
    def create_order(first_name, last_name, address, metro_station, phone, rent_time, delivery_date, comment, color):
        payload = {
            "firstName": first_name,
            "lastName": last_name,
            "address": address,
            "metroStation": metro_station,
            "phone": phone,
            "rentTime": rent_time,
            "deliveryDate": delivery_date,
            "comment": comment,
            "color": color
        }
        return requests.post(url=Url.ORDER_ENDPOINT, json = payload)
    
    
    @staticmethod
    @allure.step("Получение списка заказов")
    def get_orders():
        return requests.get(url=Url.ORDER_ENDPOINT)