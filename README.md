# Healer Shield

## 🧠 Description
Healer Shield is a turn-based combat game developed in Python using object-oriented programming principles.

The player controls the **Shielded Knight**, a warrior who can attack enemies with a sword and restore health using a shield-based healing skill. The goal is to defeat three elemental enemies in sequence before the player is defeated.

---

## ⚙️ Technologies
- Python
- Object-Oriented Programming (OOP)
- Console / terminal interface

---

## 🚀 How to run

```bash
python main.py
```

---

## 🎮 Gameplay
The game is played in turns against one enemy at a time.

On each player turn, you can choose between:

- **Attack** → Sword Slash
- **Heal** → Shield Absorb

After the player acts, the current enemy attacks automatically if it is still alive.

The game ends when:
- the player defeats all enemies
- or the player loses all HP

---

## 👤 Characters

### Player
- **Shielded Knight**
- HP: 30
- Damage: 7
- Heal: 6

### Enemies
- **Dark Thorns**
  - HP: 20
  - Damage: 4
  - Attack: Leaf Blade

- **Red Tail**
  - HP: 18
  - Damage: 6
  - Attack: Fire Claw

- **Hydro Crusher**
  - HP: 22
  - Damage: 5
  - Attack: Water Hammer

---

## 🧱 Project Structure

```text
healer_shield/
│
├── domain/
│   ├── entity.py
│   ├── enemy.py
│   ├── player.py
│   ├── plant_enemy.py
│   ├── fire_enemy.py
│   └── water_enemy.py
│
├── engine/
│   └── game.py
│
├── ui/
│   └── console_ui.py
│
└── main.py
```

---

## 🧠 OOP Concepts Applied

### Abstraction
The `Entity` class represents the shared behavior of all game entities.
It defines common attributes such as name, HP, and damage, and declares the abstract `attack()` method.

### Inheritance
The class hierarchy reuses behavior through inheritance:

- `Player` inherits from `Entity`
- `Enemy` inherits from `Entity`
- `PlantEnemy`, `FireEnemy`, and `WaterEnemy` inherit from `Enemy`

### Polymorphism
Each entity implements its own version of `attack()`.
This allows the game engine to call attacks without needing to know the exact enemy type.

### Encapsulation
Internal attributes such as `_name`, `_hp`, and `_damage` are kept protected and accessed through methods like:
- `get_name()`
- `get_hp()`
- `take_damage()`

---

## ⚙️ Architecture
The project is divided into three layers:

- **domain/** → game entities and rules
- **engine/** → game flow and turn management
- **ui/** → console interaction

This separation keeps the code organized and easier to maintain.

---

## 📈 Learnings
During this project I worked on:
- class design and inheritance
- abstract base classes
- polymorphism
- encapsulation
- turn-based game flow
- separation of responsibilities

---

## 🔧 Possible Improvements
- elemental weaknesses and resistances
- enemy AI behaviors
- multiple enemies per battle
- more player abilities
- status effects
- save/load system

---

## 🧩 Challenge Context
This project was developed as part of **Penguin Academy – Batch 5.0**.

- **Stage:** The Huddle
- **Challenge:** Iceforge – The Origin of Classes

The main goal of the challenge was to build a functional system applying core object-oriented programming concepts in a structured way.

---

## 👤 Author
Project developed by Mathías López Brown(mathiaslopezbrown).