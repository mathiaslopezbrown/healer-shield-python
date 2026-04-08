from .entity import Entity  # Relative import from the same package


class Enemy(Entity):
    def __init__(self, name: str, hp: int, damage: int, attack_name: str):
        super().__init__(name, hp, damage)
        self._attack_name = attack_name

    def get_attack_name(self) -> str:
        return self._attack_name