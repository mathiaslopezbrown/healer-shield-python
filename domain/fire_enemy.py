from .enemy import Enemy
from .entity import Entity


class FireEnemy(Enemy):
    def __init__(self):
        super().__init__("Red Tail", 18, 6, "Fire Claw")

    def attack(self, target: Entity):
        target.take_damage(self._damage)
        return self._damage