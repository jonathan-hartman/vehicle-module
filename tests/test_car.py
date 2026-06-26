from unittest.mock import mock_open

import pytest

from vehicle_module.car import Car


@pytest.fixture
def my_car():
    return Car(make="TestMake", model="TestModel", year=2000)


def test_car(my_car):
    assert my_car.make == "TestMake"
    assert my_car.fuel == "gasoline"
    assert my_car.name == "A 2000 TestMake TestModel"


def test_car_noises(my_car):
    assert my_car.honk_horn() == "Honk! Honk!"
    assert my_car.make_engine_noise() == "putt putt"
    my_car.speed = 99
    # assert my_car.make_engine_noise() == "vroom!"


def test_car_glyph(my_car, monkeypatch):
    file_content = """
1234567890
1234567890
1234567890
1234567890
"""
    mock = mock_open(read_data=file_content)
    monkeypatch.setattr("builtins.open", mock)

    assert isinstance(my_car.glyph, str)
    assert my_car.glyph == file_content.strip()


# def test_car_noises():
#     with patch.object(BaseEngine, "make_engine_noise", return_value="TEST NOISE") as mock_method:
#         my_car = Car(make="Toyota", model="Corolla", year=2020, engine=BaseEngine)

#         assert my_car.honk_horn() == "Honk! Honk!"
#         assert my_car.make_engine_noise() == "TEST NOISE"

#         mock_method.assert_called_once()
