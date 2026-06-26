import pytest

import vehicle_module


def test_honk_horn():
    assert vehicle_module.horn_noises.honk_horn(2) == "Honk! Honk! "


@pytest.mark.parametrize("times", [-1, 0, 11, 999])
def test_honk_horn_zero(times):
    with pytest.raises(ValueError):
        vehicle_module.horn_noises.honk_horn(times)


def test_honk_horn_is_string():
    with pytest.raises(TypeError):
        vehicle_module.horn_noises.honk_horn("Two")
