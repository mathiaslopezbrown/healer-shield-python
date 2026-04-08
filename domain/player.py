from .entity import Entity


class Player(Entity):
    def __init__(self):
        super().__init__("Shielded Knight", 30, 7)
        self._max_hp = 30
        self._heal_amount = 6

    def attack(self, target: Entity):
        target.take_damage(self._damage)
        return self._damage

    def heal(self):
        old_hp = self._hp

        self._hp += self._heal_amount

        if self._hp > self._max_hp:
            self._hp = self._max_hp

        actual_heal = self._hp - old_hp
        return actual_heal
    
    def get_heal_amount(self) -> int:
        return self._heal_amount