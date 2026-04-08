from abc import ABC, abstractmethod  # Abstract Base Class support


class Entity(ABC):
    def __init__(self, name: str, hp: int, damage: int):
        self._name = name
        self._hp = hp
        self._damage = damage

    def take_damage(self, amount: int):
        if amount < 0:  # Ignore invalid negative damage
            return
        self._hp -= amount
        if self._hp < 0:
            self._hp = 0

    def is_alive(self) -> bool:
        return self._hp > 0

    def get_name(self) -> str:
        return self._name

    def get_hp(self) -> int:
        return self._hp
    
    def get_damage(self) -> int:
        return self._damage

    @abstractmethod
    def attack(self, target: "Entity"):
        pass