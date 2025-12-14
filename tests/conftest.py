import pytest

from helpers import generate_new_courier_and_return_login_password
from methods.courier_methods import CourierMethods
#from url import Url

@pytest.fixture (scope = 'function')
def generate_courier_and_cleanup():
    login, password, first_name = generate_new_courier_and_return_login_password()

    yield [login, password, first_name]

    response = CourierMethods.get_login_courier(login, password)
    login_id = response.json()
    CourierMethods.delete_courier(login_id["id"])
    
@pytest.fixture (scope = 'function')
def generate_courier_exit_and_cleanup():
    login, password, first_name = generate_new_courier_and_return_login_password()
    CourierMethods.create_courier(login, password, first_name)

    yield [login, password, first_name]

    response = CourierMethods.get_login_courier(login, password)
    login_id = response.json()
    CourierMethods.delete_courier(login_id["id"])