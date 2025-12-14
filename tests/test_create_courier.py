import pytest
import allure


from methods.courier_methods import CourierMethods
from data import DATASET


class TestCreateCourier:

    @allure.title("Тест успешное созданиe курьера")
    def test_create_couerier_success(self, generate_courier_and_cleanup):

        login, password, first_name = generate_courier_and_cleanup
        response = CourierMethods.create_courier(login, password, first_name)        
        result = response.json()
        assert response.status_code == 201
        assert result  == {"ok": True}

    
    @allure.title("Тест нельзя создать двух одинаковых курьеров")
    def test_create_dublicat_courier_failed(self, generate_courier_and_cleanup):

        login, password, first_name = generate_courier_and_cleanup
        courier_1 = CourierMethods.create_courier(login, password, first_name)
        assert courier_1.status_code == 201
        
        courier_2 = CourierMethods.create_courier(login, password, first_name)
        result = courier_2.json()       
        assert courier_2.status_code == 409   
        assert result == {"code": 409, "message": "Этот логин уже используется. Попробуйте другой."}    

    
    @allure.title("Тест невозможно создать курьера, если не заполнено хотя бы одно обязательное поле")
    @pytest.mark.parametrize('data', DATASET)
    def test_create_courier_not_required_field_failed(self, data):

        login = data.get('login')
        password = data.get('password')
        first_name = data.get('first_name')
        response = CourierMethods.create_courier(login, password, first_name)
        result = response.json()
        assert response.status_code == 400
        assert result == {"code": 400, "message": "Недостаточно данных для создания учетной записи"}