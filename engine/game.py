from domain.player import Player  # Absolute imports
from domain.plant_enemy import PlantEnemy
from domain.fire_enemy import FireEnemy
from domain.water_enemy import WaterEnemy
from ui.console_ui import ConsoleUI


class Game:
    def __init__(self):
        self._player = Player()
        self._enemies = [PlantEnemy(), FireEnemy(), WaterEnemy()]
        self._current_enemy_index = 0
        self._ui = ConsoleUI()

    def get_current_enemy(self):
        if self._current_enemy_index < len(self._enemies):
            return self._enemies[self._current_enemy_index]
        return None

    def player_turn(self):
        enemy = self.get_current_enemy()

        while True:
            self._ui.show_actions()
            choice = self._ui.get_player_choice()

            if choice == "1":
                self._ui.show_player_attack(self._player)
                self._player.attack(enemy)
                break
            elif choice == "2":
                healed = self._player.heal()
                self._ui.show_player_heal(self._player, healed)
                break
            else:
                self._ui.show_invalid_option()

    def enemy_turn(self):
        enemy = self.get_current_enemy()

        if enemy is not None and enemy.is_alive():
            self._ui.show_enemy_attack(enemy)
            enemy.attack(self._player)

    def handle_enemy_defeat(self) -> bool:
        enemy = self.get_current_enemy()

        if enemy is not None and not enemy.is_alive():
            self._ui.show_enemy_defeated(enemy)
            self._current_enemy_index += 1

            next_enemy = self.get_current_enemy()
            if next_enemy is not None:
                self._ui.show_new_enemy(next_enemy)
            return True
        return False

    def is_game_over(self) -> bool:
        if not self._player.is_alive():
            return True

        if self._current_enemy_index >= len(self._enemies):
            return True

        return False

    def show_final_result(self):
        if self._player.is_alive():
            self._ui.show_victory()
        else:
            self._ui.show_defeat()

    def run(self):
        self._ui.show_welcome()

        current_enemy = self.get_current_enemy()
        self._ui.show_first_enemy(current_enemy)

        while not self.is_game_over():
            self._ui.show_status(self._player, self.get_current_enemy())
            self.player_turn()

            enemy_defeated = self.handle_enemy_defeat()
            if self.is_game_over():
                break

            if enemy_defeated:
                continue

            self.enemy_turn()

            if not self._player.is_alive():
                break

        self.show_final_result()