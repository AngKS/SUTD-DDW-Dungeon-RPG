"""OOP concept module: the class hierarchy for everything that lives in the dungeon.

Mirrors the Week 4-5 course style:
  * private attributes with a single leading underscore (self._hp)
  * @property getters (and validated setters where it matters)
  * assert precondition checks in __init__
  * inheritance via super().__init__(...)
  * dunder methods: __init__, __str__, __eq__, __lt__
  * polymorphism: subclasses override power()/take_damage()

Hierarchy:
    Entity                      (name + hit points)
     +-- Character              (adds an attack stat, can attack_target)
          +-- Hero              (xp/level/gold/inventory; power() adds weapon damage)
          +-- Enemy             (xp reward + threat; __lt__ sorts by threat)
               +-- Goblin       (sneaky: +1 power)
               +-- Slime        (resists damage -- overrides take_damage)   [TODO]
               +-- Dragon       (enrages as it is wounded -- overrides power)

    Item                        (name + value; __lt__ sorts by value)        [TODO]
     +-- Weapon                 (adds damage)
     +-- Potion                 (adds heal; apply() heals a target)

Blocks between `# SOLUTION-START <id>` and `# SOLUTION-END <id>` are what participants
implement. `scripts/make_starter.py` turns each into a `raise NotImplementedError` stub.
"""
from __future__ import annotations

from typing import Optional

Number = int | float


# ======================================================================================
# Entity / Character  (encapsulation + inheritance)
# ======================================================================================
class Entity:
    """Anything with a name and hit points."""

    def __init__(self, name: str, hp: int) -> None:
        assert isinstance(name, str) and name != "", "name must be a non-empty string"
        assert isinstance(hp, int) and hp > 0, "hp must be a positive int"
        self._name: str = name
        self._max_hp: int = hp
        self._hp: int = hp

    @property
    def name(self) -> str:
        return self._name

    @property
    def hp(self) -> int:
        return self._hp

    @property
    def max_hp(self) -> int:
        return self._max_hp

    @property
    def is_alive(self) -> bool:
        """True while this entity still has hit points left.

        Big-O target: O(1).  Concept: read-only @property (Week 4 encapsulation).
        """
        # SOLUTION-START oop-is-alive | return True while _hp is above 0
        return self._hp > 0
        # SOLUTION-END oop-is-alive

    def take_damage(self, amount: int) -> None:
        """Reduce this entity's hp by `amount`, clamped so hp never goes below 0.

        Do NOT let hp go negative. Big-O target: O(1).
        Concept: encapsulation -- mutate the private field through a method (Week 4).
        """
        # SOLUTION-START oop-take-damage | set _hp to max(0, _hp - amount)
        self._hp = max(0, self._hp - amount)
        # SOLUTION-END oop-take-damage

    def heal(self, amount: int) -> None:
        """Restore hp by `amount`, never exceeding max_hp."""
        self._hp = min(self._max_hp, self._hp + amount)

    def __str__(self) -> str:
        return f"{self._name} ({self._hp}/{self._max_hp} HP)"


class Character(Entity):
    """An Entity that can attack. Adds an attack stat."""

    def __init__(self, name: str, hp: int, attack: int) -> None:
        super().__init__(name, hp)
        assert isinstance(attack, int) and attack >= 0, "attack must be a non-negative int"
        self._attack: int = attack

    @property
    def attack(self) -> int:
        return self._attack

    def power(self) -> int:
        """Damage dealt in one hit. Subclasses override this (polymorphism)."""
        return self._attack

    def attack_target(self, target: Entity) -> int:
        """Hit `target` for self.power() damage and return the damage dealt."""
        dmg = self.power()
        target.take_damage(dmg)
        return dmg


# ======================================================================================
# Hero
# ======================================================================================
class Hero(Character):
    """The player character. Carries loot, levels up, and swings the equipped weapon."""

    def __init__(self, name: str, hp: int, attack: int) -> None:
        super().__init__(name, hp, attack)
        self._xp: int = 0
        self._level: int = 1
        self._gold: int = 0
        self._inventory: list[Item] = []
        self._weapon: Optional[Weapon] = None

    @property
    def xp(self) -> int:
        return self._xp

    @property
    def level(self) -> int:
        return self._level

    @property
    def gold(self) -> int:
        return self._gold

    @property
    def inventory(self) -> list[Item]:
        return self._inventory

    @property
    def weapon(self) -> Optional[Weapon]:
        return self._weapon

    def power(self) -> int:
        """A Hero's hit adds the equipped weapon's damage (polymorphic override)."""
        bonus = self._weapon.damage if self._weapon is not None else 0
        return self._attack + bonus

    def add_item(self, item: Item) -> None:
        self._inventory.append(item)

    def equip(self, weapon: "Weapon") -> None:
        self._weapon = weapon

    def add_gold(self, amount: int) -> None:
        self._gold += amount

    def gain_xp(self, amount: int) -> None:
        """Gain xp and level up (each level costs level*20 xp; grants hp + attack)."""
        self._xp += amount
        while self._xp >= self._level * 20:
            self._xp -= self._level * 20
            self._level += 1
            self._max_hp += 10
            self._hp = self._max_hp
            self._attack += 2


# ======================================================================================
# Enemy family  (inheritance + polymorphism + __lt__)
# ======================================================================================
class Enemy(Character):
    """A dungeon monster. Sorted in the bestiary by `threat` via __lt__."""

    def __init__(self, name: str, hp: int, attack: int, xp_reward: int, threat: int) -> None:
        super().__init__(name, hp, attack)
        self._xp_reward: int = xp_reward
        self._threat: int = threat

    @property
    def xp_reward(self) -> int:
        return self._xp_reward

    @property
    def threat(self) -> int:
        return self._threat

    def __lt__(self, other: object) -> bool:
        # Provided so the bestiary sort works; mirrors Fraction/Vertex __lt__ from class.
        if not isinstance(other, Enemy):
            return NotImplemented
        return self._threat < other._threat

    def __str__(self) -> str:
        return f"{self._name} (threat {self._threat}, {self._hp}/{self._max_hp} HP)"


class Goblin(Enemy):
    """Sneaky: hits for a little more than its base attack."""

    def power(self) -> int:
        return self._attack + 1


class Slime(Enemy):
    """Squishy: resists incoming damage, taking only part of each hit."""

    def take_damage(self, amount: int) -> None:
        """Override the base rule: a slime only takes HALF of `amount` (rounded down),
        but always at least 1. Then defer to the normal Entity behaviour via super().

        Big-O target: O(1).  Concept: polymorphism + inheritance/super() (Week 5).
        """
        # SOLUTION-START oop-slime-resist | reduced = max(1, amount // 2); super().take_damage(reduced)
        reduced = max(1, amount // 2)
        super().take_damage(reduced)
        # SOLUTION-END oop-slime-resist


class Dragon(Enemy):
    """Enrages as it is wounded: power grows with missing hp."""

    def power(self) -> int:
        missing = self._max_hp - self._hp
        return self._attack + missing // 10


# ======================================================================================
# Item family  (dunder __lt__ ties OOP to the sorting minigame)
# ======================================================================================
class Item:
    """A piece of loot. Ordered by value via __lt__ so the vault can be sorted."""

    def __init__(self, name: str, value: int) -> None:
        assert isinstance(name, str) and name != "", "name must be a non-empty string"
        assert isinstance(value, int) and value >= 0, "value must be a non-negative int"
        self._name: str = name
        self._value: int = value

    @property
    def name(self) -> str:
        return self._name

    @property
    def value(self) -> int:
        return self._value

    def __lt__(self, other: object) -> bool:
        """Return True when this item is worth LESS than `other`.

        The sorting algorithms in inventory.py compare items with `<`, so this dunder is
        what makes `bubble_sort([...items...])` order them cheapest-first.
        Big-O target: O(1).  Concept: __lt__ operator overloading (Week 4/5, like Fraction).
        """
        # SOLUTION-START oop-item-lt | if not an Item return NotImplemented; else _value < other._value
        if not isinstance(other, Item):
            return NotImplemented
        return self._value < other._value
        # SOLUTION-END oop-item-lt

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Item):
            return NotImplemented
        return self._name == other._name and self._value == other._value

    __hash__ = None  # Items are mutable-ish loot; compared, not hashed.

    def __str__(self) -> str:
        return f"{self._name} (worth {self._value}g)"


class Weapon(Item):
    """An Item you can equip for bonus damage."""

    def __init__(self, name: str, value: int, damage: int) -> None:
        super().__init__(name, value)
        assert isinstance(damage, int) and damage >= 0, "damage must be a non-negative int"
        self._damage: int = damage

    @property
    def damage(self) -> int:
        return self._damage

    def __str__(self) -> str:
        return f"{self._name} (worth {self._value}g, +{self._damage} dmg)"


class Potion(Item):
    """An Item you can drink to heal."""

    def __init__(self, name: str, value: int, heal: int) -> None:
        super().__init__(name, value)
        assert isinstance(heal, int) and heal >= 0, "heal must be a non-negative int"
        self._heal: int = heal

    @property
    def heal(self) -> int:
        return self._heal

    def apply(self, target: Entity) -> None:
        target.heal(self._heal)

    def __str__(self) -> str:
        return f"{self._name} (worth {self._value}g, heals {self._heal})"


# ======================================================================================
# Factories: build objects from the plain-data tables in content.py (complete)
# ======================================================================================
_ENEMY_CLASSES = {"Goblin": Goblin, "Slime": Slime, "Dragon": Dragon, "Enemy": Enemy}


def make_enemy(stats: dict) -> Enemy:
    cls = _ENEMY_CLASSES.get(stats.get("kind", "Enemy"), Enemy)
    return cls(stats["name"], stats["hp"], stats["attack"], stats["xp"], stats["threat"])


def make_item(data: dict) -> Item:
    kind = data.get("kind", "Item")
    if kind == "Weapon":
        return Weapon(data["name"], data["value"], data["damage"])
    if kind == "Potion":
        return Potion(data["name"], data["value"], data["heal"])
    return Item(data["name"], data["value"])
