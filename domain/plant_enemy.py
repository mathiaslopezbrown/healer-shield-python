from .enemy import Enemy
from .entity import Entity


class PlantEnemy(Enemy):
    def __init__(self):
        super().__init__("Dark Thorns", 20, 4, "Leaf Blade")

    def attack(self, target: Entity):
        target.take_damage(self._damage)
        return self._damage