from typing import Optional

from .engines.base_engine import BaseEngine
from .engines.gas_engine import GasEngine
from .vehicle import Vehicle


class Car(Vehicle):
    def __init__(
        self,
        make: str,
        model: str,
        year: int,
        color: str = "grey",
        engine: Optional[BaseEngine] = None,
    ):
        super().__init__()
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.engine = engine or GasEngine()

        self.name = f"A {year} {make} {model}"

    def honk_horn(self):
        return "Honk! Honk!"

    def paint(self, new_color: str) -> None:
        """
        Paint the car a new color.

        Args:
            new_color (str): The color to paint the car.

        Returns:
            None
        """
        self.color = new_color

    def make_engine_noise(self):
        return self.engine.make_engine_noise()

    @property
    def fuel(self):
        return self.engine.fuel_type

    @property
    def glyph_file(self):
        return "car.glyph"


# class GasolineCar(Car):
#     pass


# class ElectricCar(Car):
#     def __init__(self, make, model, year, color="grey", fuel="electric"):
#         super().__init__(make=make, model=model, year=year, color=color, fuel=fuel)

#     def make_engine_noise(self):
#         return "hmmmmm"
