from abc import ABC, abstractmethod
from importlib.resources import as_file, files

from . import glyphs


class Vehicle(ABC):
    vehicle_count = 0

    def __init__(self):
        self.speed = 0
        Vehicle.vehicle_count += 1

    @abstractmethod
    def make_engine_noise(self):
        pass

    @property
    @abstractmethod
    def glyph_file(self):
        pass

    @property
    def glyph(self):
        resource = files(glyphs).joinpath(self.glyph_file)
        with as_file(resource) as path, open(path, "r", encoding="utf-8") as f:
            glyph_string = f.read().strip()
        return glyph_string
