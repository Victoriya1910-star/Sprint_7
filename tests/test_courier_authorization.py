import pytest
import allure


from methods.courier_methods import CourierMethods
from data import DATA_AVYORIZATION
from helpers import generate_new_courier_and_return_login_password
from data import DATA_AVYORIZATION_FAILED


class TestAuthorizationCourier:

    @allure.title("Тест успешная авторизация курьера")
    def test_authorization_courier_success(self, generate_courier_exit_and_cleanup):

        login, password, first_name = generate_courier_exit_and_cleanup
        authorization = CourierMethods.get_login_courier(login, password)
        result = authorization.json()
        assert authorization.status_code == 200
        assert isinstance(result["id"], int)



    @allure.title("Тест для авторизации нужно передать все обязательные поля")
    @pytest.mark.parametrize('data', DATA_AVYORIZATION)
    def test_authorization_courier_not_required_field_failed(self, data):
        
        login = data.get('login')
        password = data.get('password')
        response = CourierMethods.get_login_courier(login, password)
        result = response.json()
        assert response.status_code == 400
        assert result == {"code": 400, "message": "Недостаточно данных для входа"}



    @allure.title("Тест авторизация с ошибкой  в логине или пароле")
    @pytest.mark.parametrize('data', DATA_AVYORIZATION_FAILED)
    def test_authorization_with_failed(self, data):

        login = data.get('login')
        password = data.get('password')
        response = CourierMethods.get_login_courier(login, password)
        result = response.json()
        assert response.status_code == 404
        assert result == {"code": 404, "message": "Учетная запись не найдена"}



    @allure.title("Тест авторизация под несуществующим пользователем, запрос возвращает ошибку")
    def test_authorization_non_existent_courier_failed(self):
        
        login, password, first_name = generate_new_courier_and_return_login_password()
        response =CourierMethods.get_login_courier(login, password)
        result = response.json()
        assert response.status_code == 404
        assert result == {"code": 404, "message": "Учетная запись не найдена"}



      

