from .base_engine import BaseEngine


class ElectricEngine(BaseEngine):
    def __init__(self, acceleration=40, top_speed=100, fuel_type="electric"):
        super().__init__(acceleration, top_speed, fuel_type)

    def make_engine_noise(self):
        return "hmmmmmm"
