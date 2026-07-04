"""OOP tests -- Entity/Character/Hero/Enemy/Item.

Targets TODOs: oop-is-alive, oop-take-damage, oop-item-lt, oop-slime-resist.
The Hero/Dragon polymorphism and factories are provided; tested here for completeness.
"""
import pytest

from dungeon.entities import (Character, Dragon, Entity, Goblin, Hero, Item, Potion,
                              Slime, Weapon, make_enemy, make_item)


# --- encapsulation: take_damage / is_alive  [oop-take-damage, oop-is-alive] -----------
def test_take_damage_reduces_hp():
    e = Entity("Dummy", 30)
    e.take_damage(10)
    assert e.hp == 20


def test_take_damage_never_goes_negative():
    e = Entity("Dummy", 10)
    e.take_damage(999)
    assert e.hp == 0            # clamped, not -989


def test_is_alive_true_then_false():
    e = Entity("Dummy", 5)
    assert e.is_alive is True
    e.take_damage(5)
    assert e.is_alive is False


def test_heal_does_not_exceed_max():
    e = Entity("Dummy", 20)
    e.take_damage(15)
    e.heal(100)
    assert e.hp == 20


# --- __lt__ ties OOP to sorting  [oop-item-lt] ----------------------------------------
def test_item_lt_orders_by_value():
    cheap = Item("Spoon", 1)
    dear = Item("Ruby", 88)
    assert (cheap < dear) is True
    assert (dear < cheap) is False


def test_items_are_sortable_via_lt():
    items = [Item("b", 30), Item("a", 5), Item("c", 50)]
    items.sort()               # uses Item.__lt__ only
    assert [it.value for it in items] == [5, 30, 50]


# --- inheritance + polymorphism -------------------------------------------------------
def test_hero_power_adds_weapon_damage():
    h = Hero("Hero", 40, 8)
    assert h.power() == 8       # no weapon yet
    h.equip(Weapon("Sword", 10, 5))
    assert h.power() == 13      # 8 + 5 (polymorphic override of Character.power)


def test_goblin_hits_harder_than_base():
    g = Goblin("Gob", 14, 5, 8, 3)
    assert g.power() == 6       # base attack 5 + 1


def test_dragon_enrages_when_wounded():
    d = Dragon("Drake", 100, 12, 100, 99)
    assert d.power() == 12      # unwounded
    d.take_damage(50)          # missing 50 -> +5
    assert d.power() == 17


def test_slime_resists_damage():
    """[oop-slime-resist] a Slime takes only half (rounded down), min 1."""
    s = Slime("Slime", 20, 4, 10, 4)
    s.take_damage(10)
    assert s.hp == 15          # took 5, not 10
    s2 = Slime("Slime", 20, 4, 10, 4)
    s2.take_damage(1)
    assert s2.hp == 19         # min 1 damage even though 1//2 == 0


def test_enemy_lt_orders_by_threat():
    weak = Goblin("Gob", 14, 5, 8, 3)
    strong = Dragon("Drake", 60, 12, 100, 99)
    assert (weak < strong) is True


# --- potion + factories (provided) ----------------------------------------------------
def test_potion_apply_heals_target():
    h = Hero("Hero", 40, 8)
    h.take_damage(30)
    Potion("Elixir", 25, 20).apply(h)
    assert h.hp == 30


def test_make_enemy_builds_the_right_subclass():
    d = make_enemy({"name": "Order-Dragon", "hp": 60, "attack": 12, "xp": 100,
                    "threat": 99, "kind": "Dragon"})
    assert isinstance(d, Dragon)


def test_make_item_builds_weapon_and_potion():
    w = make_item({"name": "Blade", "value": 20, "kind": "Weapon", "damage": 7})
    p = make_item({"name": "Tonic", "value": 15, "kind": "Potion", "heal": 10})
    assert isinstance(w, Weapon) and w.damage == 7
    assert isinstance(p, Potion) and p.heal == 10


def test_init_rejects_bad_values():
    with pytest.raises(AssertionError):
        Entity("", 10)         # empty name
    with pytest.raises(AssertionError):
        Entity("x", -5)        # non-positive hp
