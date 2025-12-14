import requests
import allure


from url import Url



class CourierMethods:

    @staticmethod
    @allure.step("Создание курьера")
    def create_courier(login, password, first_name):
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        return requests.post(url=Url.COURIER_ENDPOINT, json = payload)
    

    @staticmethod
    @allure.step("Получение логина курьера в системе")
    def get_login_courier(login, password):
        payload = {
            "login": login,
            "password": password
        }
        return requests.post(url=Url.GET_LOGIN_COURIER_ENDPOINT, json = payload)


    @staticmethod
    @allure.step("Удаление курьера")
    def delete_courier(id):        
        payload = {
            "id": "3"
        }        
        return requests.delete(url=Url.DELETE_COURIER_ENDPOINT + "/" + str(id) , json = payload)
    


   