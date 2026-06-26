import sys

sys.path.insert(0, "./src")

from vehicle_module.car import Car, ElectricCar, GasolineCar

total_tests = 3
passed_tests = 0
failed_tests = 0

my_car = Car(make="Toyota", model="Corolla", year=1996)
if (
    my_car.make == "Toyota"
    and my_car.model == "Corolla"
    and my_car.year == 1996
    and my_car.name == "A 1996 Toyota Corolla"
):
    passed_tests += 1
else:
    failed_tests += 1

if my_car.honk_horn() == "Honk! Honk!":
    passed_tests += 1
else:
    failed_tests += 1

if my_car.make_engine_noise() == "putt putt":
    passed_tests += 1
else:
    failed_tests += 1


gas_car = GasolineCar(make="Toyota", model="Yaris", year=2008)
if gas_car.fuel == "gasoline":
    passed_tests += 1
else:
    failed_tests += 1

electric_car = ElectricCar(make="Skoda", model="Elroq", year=2024)
if electric_car.fuel == "electric":
    passed_tests += 1
else:
    failed_tests += 1

if electric_car.make_engine_noise() == "hmmmmm":
    passed_tests += 1
else:
    failed_tests += 1

print(f"Passed Tests: {passed_tests}")
print(f"Failed Tests: {failed_tests}")
