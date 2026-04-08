from .enemy import Enemy
from .entity import Entity


class WaterEnemy(Enemy):
    def __init__(self):
        super().__init__("Hydro Crusher", 22, 5, "Water Hammer")

    def attack(self, target: Entity):
        target.take_damage(self._damage)
        return self._damage