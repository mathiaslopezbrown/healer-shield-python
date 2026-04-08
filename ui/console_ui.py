class ConsoleUI:
    def show_welcome(self):
        print("Welcome to Healer Shield!")

    def show_first_enemy(self, enemy):
        if enemy is not None:
            print(f"The first enemy appears: {enemy.get_name()}!")

    def show_status(self, player, enemy):
        print("\n" + "=" * 40)
        print("HEALER SHIELD")
        print("=" * 40)
        print(f"Player: {player.get_name()} | HP: {player.get_hp()}")

        if enemy is not None:
            print(f"Enemy: {enemy.get_name()} | HP: {enemy.get_hp()}")

        print("=" * 40)

    def show_actions(self):
        print("Choose an action:")
        print("1. Attack")
        print("2. Heal")

    def get_player_choice(self) -> str:
        return input(">>").strip()  # Remove extra spaces from user input

    def show_invalid_option(self):
        print("Invalid option. Please choose 1 or 2.")

    def show_player_attack(self, player):
        print(f"{player.get_name()} uses Sword Slash!")

    def show_player_heal(self, player, heal_amount):
        print(f"{player.get_name()} uses Shield Absorb and heals {heal_amount} HP!")

    def show_enemy_attack(self, enemy):
        print(f"{enemy.get_name()} uses {enemy.get_attack_name()}!")

    def show_enemy_defeated(self, enemy):
        print(f"{enemy.get_name()} has been defeated!")

    def show_new_enemy(self, enemy):
        if enemy is not None:
            print(f"A new enemy appears: {enemy.get_name()}!")

    def show_victory(self):
        print("\n" + "=" * 40)
        print("Victory! Shielded Knight defeated all enemies!")
        print("=" * 40)

    def show_defeat(self):
        print("\n" + "=" * 40)
        print("Defeat... Shielded Knight has fallen.")
        print("=" * 40)