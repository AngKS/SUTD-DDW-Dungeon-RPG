"""The game engine: state + screens that glue the concept modules into a playable RPG.

This module is COMPLETE -- participants do not edit it. It calls the code they implement
(entities, inventory, exploration, world, traversal, analysis). Any call into an
unimplemented TODO raises NotImplementedError, which the engine catches and turns into a
friendly "implement this first" hint -- so the running game doubles as a to-do tracker.
"""
from __future__ import annotations

from . import art, content, inventory, ui
from .analysis import (asymptotic_relation, classify_complexity, is_correct,
                       measure_growth)
from .entities import Hero, Potion, make_enemy, make_item
from .exploration import count_treasure, solve_relic
from .traversal import TraverseBFS, discovery_order
from .world import build_dungeon


class Game:
    def __init__(self) -> None:
        self.hero: Hero | None = None
        self.graph = None
        self.current: str = content.ENTRANCE
        self.enemies: dict = {}
        self.cleared: set[str] = set()
        self.vault_sorted = False
        self.treasure_taken = False
        self.relic_solved = False
        self.oracle_idx = 0
        self.running = False

    # ---- lifecycle -------------------------------------------------------------------
    def start(self) -> None:
        self.title()
        try:
            self.new_game()
        except NotImplementedError as exc:
            self.onboarding(exc)
            return
        self.run()

    def new_game(self) -> None:
        h = Hero(content.HERO_START["name"], content.HERO_START["hp"], content.HERO_START["attack"])
        weapon = make_item(content.STARTER_WEAPON)
        h.add_item(weapon)
        h.equip(weapon)
        h.add_item(make_item(content.STARTER_POTION))
        self.hero = h
        self.graph = build_dungeon()           # needs graph-add-edge / graph-add-neighbour
        self.current = content.ENTRANCE
        self.enemies = {
            room: (make_enemy(content.ENEMY_STATS[key]) if key else None)
            for room, key in content.ROOM_ENEMY.items()
        }
        self.cleared = set()

    # ---- screens ---------------------------------------------------------------------
    def title(self) -> None:
        ui.clear()
        ui.line(ui.colour(art.TITLE, "cyan"))
        for row in art.INTRO:
            ui.slow("   " + row)
        ui.line()
        ui.pause()

    def onboarding(self, exc: Exception) -> None:
        ui.clear()
        ui.banner("WORKSHOP STARTER -- the dungeon is not built yet")
        ui.line()
        ui.line("The engine is wired up, but the map cannot be assembled until you build")
        ui.line("the graph. The first thing the game needs is:")
        ui.line()
        ui.line(ui.colour(f"    {exc}", "yellow"))
        ui.line()
        ui.line("Recommended first steps (each has tests in tests/):")
        ui.line("   1. OOP        -- Entity.is_alive, Entity.take_damage, Item.__lt__")
        ui.line("   2. Graph      -- Vertex.add_neighbour, Graph.add_edge, get_neighbours_ids")
        ui.line()
        ui.line("Run the tests to see exactly what to do:")
        ui.line(ui.colour("   python -m pytest -q", "green"))
        ui.line()
        ui.line("Once the graph builds, `python play.py` drops you into the dungeon.")
        ui.line()

    def run(self) -> None:
        self.running = True
        self.enter_room(self.current)
        while self.running:
            if not self.hero.is_alive:
                self.game_over()
                return
            self.show_menu()
            choice = ui.ask("action > ").strip().lower()
            handler = {
                "m": self.act_move, "t": self.act_travel, "x": self.act_map,
                "o": self.act_oracle, "a": self.act_here, "i": self.act_status,
                "h": self.show_help, "q": self.act_quit,
            }.get(choice)
            if handler is None:
                ui.line(ui.colour("  (unknown action -- type h for help)", "yellow"))
                continue
            try:
                handler()
            except NotImplementedError as exc:
                ui.line()
                ui.line(ui.colour(f"  [ not implemented yet ] {exc}", "yellow"))
                ui.line(ui.colour("  Implement that TODO, run pytest, then try again.", "grey"))
                ui.pause()

    # ---- rooms & movement ------------------------------------------------------------
    def _special_here(self):
        return {
            "vault": ("sort the Vault", self.sort_vault),
            "gallery": ("search for treasure", self.gather_treasure),
            "cavern": ("examine the ancient relic", self.examine_relic),
        }.get(self.current)

    def enter_room(self, room: str) -> None:
        self.current = room
        info = content.ROOM_INFO[room]
        ui.clear()
        ui.banner(info["name"])
        enemy = self.enemies.get(room)
        if room == content.CORE:
            ui.line(ui.colour(art.creature("dragon"), "red"))
        elif enemy is not None and room not in self.cleared:
            ui.line(ui.colour(art.creature(content.ROOM_ENEMY[room]), "magenta"))
        ui.line("   " + info["desc"])
        ui.line()
        if room == content.CORE:
            self.core_sequence()
            return
        if enemy is not None and room not in self.cleared and enemy.is_alive:
            self.combat(enemy)

    def show_menu(self) -> None:
        neighbours = self.graph.get_neighbours_ids(self.current)
        ui.line()
        ui.line(ui.colour("   exits: " + ", ".join(sorted(neighbours)), "grey"))
        special = self._special_here()
        parts = ["[m]ove", "[t]ravel(BFS)", "[x]map(DFS)", "[o]racle"]
        if special and not self._special_done():
            parts.append(ui.colour(f"[a]{special[0]}", "green"))
        parts += ["[i]status", "[q]uit"]
        ui.line("   " + "   ".join(parts))

    def _special_done(self) -> bool:
        return {
            "vault": self.vault_sorted,
            "gallery": self.treasure_taken,
            "cavern": self.relic_solved,
        }.get(self.current, False)

    def act_move(self) -> None:
        neighbours = sorted(self.graph.get_neighbours_ids(self.current))
        ui.line("   Move where?  " + "  ".join(f"{i+1}) {n}" for i, n in enumerate(neighbours)))
        raw = ui.ask("room > ").strip().lower()
        target = None
        if raw.isdigit() and 1 <= int(raw) <= len(neighbours):
            target = neighbours[int(raw) - 1]
        elif raw in neighbours:
            target = raw
        if target is None:
            ui.line(ui.colour("  (no such exit)", "yellow"))
            return
        self.enter_room(target)

    def act_travel(self) -> None:
        """BFS shortest-path auto-travel."""
        rooms = sorted(r for r in self.graph.vertices if r != self.current)
        ui.line("   Auto-travel to which room? (BFS finds the shortest route)")
        ui.line("   " + ", ".join(rooms))
        dest = ui.ask("dest > ").strip().lower()
        if dest not in self.graph.vertices:
            ui.line(ui.colour("  (no such room)", "yellow"))
            return
        path = TraverseBFS(self.graph).get_shortest_path(self.current, dest)  # needs bfs-search
        if not path:
            ui.line(ui.colour("  (no path)", "yellow"))
            return
        ui.line(ui.colour(f"   BFS route ({len(path)-1} doors): " + " -> ".join(path), "cyan"))
        ui.pause()
        for room in path[1:]:
            self.enter_room(room)
            if not self.hero.is_alive:
                return
            # stop early if we walked into an uncleared fight room and survived; continue otherwise

    def act_map(self) -> None:
        """DFS full-dungeon exploration."""
        order = discovery_order(self.graph, self.current)
        ui.line(ui.colour("   DFS discovery order from here:", "cyan"))
        ui.line("   " + " -> ".join(order))
        ui.line()
        ui.line("   Rooms:")
        for room in order:
            mark = "x" if room in self.cleared else ("!" if self.enemies.get(room) else ".")
            name = content.ROOM_INFO[room]["name"]
            ui.line(f"     [{mark}] {room:9s} {name}")
        ui.line(ui.colour("   legend: x cleared   ! danger   . empty", "grey"))
        ui.pause()

    def act_here(self) -> None:
        special = self._special_here()
        if not special or self._special_done():
            ui.line(ui.colour("  (nothing to do here)", "yellow"))
            return
        special[1]()

    def act_status(self) -> None:
        h = self.hero
        ui.line()
        ui.line(ui.colour(f"   {h.name}  Lv.{h.level}", "bold"))
        ui.line(f"   HP {h.hp}/{h.max_hp}   power {h.power()}   gold {h.gold}   xp {h.xp}")
        weapon = h.weapon
        ui.line(f"   weapon: {weapon}" if weapon else "   weapon: none")
        ui.line("   inventory:")
        for item in h.inventory:
            ui.line(f"     - {item}")
        ui.pause()

    def show_help(self) -> None:
        ui.line("   m move | t BFS travel | x DFS map | o oracle | a act here | i status | q quit")

    def act_quit(self) -> None:
        ui.line("   You withdraw from the dungeon. (progress is not saved)")
        self.running = False

    # ---- combat (OOP polymorphism) ---------------------------------------------------
    def combat(self, enemy) -> None:
        ui.line(ui.colour(f"   A {enemy.name} blocks your path!", "magenta"))
        while enemy.is_alive and self.hero.is_alive:
            ui.line(f"     you {self.hero.hp}/{self.hero.max_hp}HP   vs   {enemy.name} {enemy.hp}/{enemy.max_hp}HP")
            if ui.AUTO:
                low = self.hero.hp < self.hero.max_hp * 0.35
                act = "p" if (low and self._has_potion()) else "a"
                ui.line(ui.colour(f"   (auto) {act}", "grey"))
            else:
                act = ui.ask("   [a]ttack [p]otion [r]un > ").strip().lower()
            if act == "r":
                ui.line("   You retreat to the doorway.")
                self.enter_room(self.current)  # re-enter resets view; enemy keeps its HP
                return
            if act == "p":
                self._use_potion()
            else:
                dmg = self.hero.attack_target(enemy)     # polymorphism: enemy.take_damage
                ui.line(ui.colour(f"   You strike for {dmg}.", "green"))
            if not enemy.is_alive:
                break
            back = enemy.attack_target(self.hero)         # polymorphism: Dragon enrages, etc.
            ui.line(ui.colour(f"   {enemy.name} hits you for {back}.", "red"))
        if not self.hero.is_alive:
            return
        ui.line(ui.colour(f"   {enemy.name} defeated!  +{enemy.xp_reward} xp", "green"))
        self.cleared.add(self.current)
        before = self.hero.level
        self.hero.gain_xp(enemy.xp_reward)
        self.hero.add_gold(enemy.threat * 4)
        if self.hero.level > before:
            ui.line(ui.colour(f"   *** LEVEL UP to Lv.{self.hero.level}! HP and power restored & raised. ***", "yellow"))
        ui.pause()

    def _has_potion(self) -> bool:
        return any(isinstance(it, Potion) for it in self.hero.inventory)

    def _use_potion(self) -> None:
        potion = next((it for it in self.hero.inventory if isinstance(it, Potion)), None)
        if potion is None:
            ui.line(ui.colour("   (no potion to drink)", "yellow"))
            return
        potion.apply(self.hero)
        self.hero.inventory.remove(potion)
        ui.line(ui.colour(f"   You drink the {potion.name}. HP now {self.hero.hp}.", "green"))

    # ---- vault: sorting + complexity readout -----------------------------------------
    def sort_vault(self) -> None:
        items = [make_item(d) for d in content.LOOT_PILE]
        ui.line(ui.colour(art.TREASURE, "yellow"))
        ui.line("   The vault floor is strewn with unsorted loot:")
        ui.line("     " + ", ".join(f"{it.name}({it.value}g)" for it in items))
        ui.line()
        ui.line("   Which sorting spell do you cast?")
        names = ["bubble_sort", "insertion_sort", "merge_sort", "heapsort"]
        for i, n in enumerate(names):
            comp = content.SORT_COMPLEXITY[n]
            ui.line(f"     {i+1}) {n:15s}  worst {comp['worst']:10s} space {comp['space']}")
        raw = ui.ask("spell > ").strip().lower()
        name = names[int(raw) - 1] if raw.isdigit() and 1 <= int(raw) <= len(names) else raw
        if name not in inventory.SORTS:
            ui.line(ui.colour("  (no such spell)", "yellow"))
            return
        sort_fn = inventory.SORTS[name]
        sort_fn(items)                       # sorts via Item.__lt__  (needs oop-item-lt + the sort TODO)
        ui.line(ui.colour("   The loot snaps into sorted order (ascending by value):", "green"))
        ui.line("     " + ", ".join(f"{it.name}({it.value}g)" for it in items))
        ui.line(ui.colour(f"   Now a binary search finds any item in O(log n). Best loot: {items[-1].name}.", "cyan"))
        if not self.vault_sorted:
            self.hero.add_gold(sum(it.value for it in items) // 4)
            self.vault_sorted = True
        ui.pause()
        self._growth_readout(name, sort_fn)

    def _growth_readout(self, name: str, sort_fn) -> None:
        ui.line()
        ui.line(ui.colour("   THE ORACLE MEASURES YOUR SPELL (empirical complexity):", "bold"))
        sizes, counts = measure_growth(sort_fn)          # counts real comparisons
        ui.line("     n:          " + "  ".join(f"{n:6d}" for n in sizes))
        ui.line("     comparisons:" + "  ".join(f"{c:6d}" for c in counts))
        verdict = classify_complexity(sizes, counts)     # needs bigo-classify
        truth = content.SORT_COMPLEXITY[name]["worst"]
        ui.line(ui.colour(f"     empirical growth  -> {verdict}", "cyan"))
        ui.line(ui.colour(f"     course's worst    -> {truth}", "grey"))
        if verdict.replace(" ", "") == truth.replace(" ", ""):
            ui.line(ui.colour("     The measurement agrees with the theory. Well cast!", "green"))
        else:
            ui.line(ui.colour("     (empirical & theoretical labels differ -- log factors hide in the counts!)", "yellow"))
        ui.pause()
        self.oracle_question()

    # ---- recursion: treasure + relic -------------------------------------------------
    def gather_treasure(self) -> None:
        ui.line("   Nested chambers branch off this hall, each holding gold and more chambers.")
        gold = count_treasure(content.TREASURE_CHAMBERS)     # recursion (needs rec-treasure)
        ui.line(ui.colour(f"   Recursively counting every chamber... total treasure: {gold}g!", "yellow"))
        if not self.treasure_taken:
            self.hero.add_gold(gold)
            self.treasure_taken = True
            ui.line(ui.colour(f"   You pocket it all. Gold now {self.hero.gold}.", "green"))
        ui.pause()

    def examine_relic(self) -> None:
        n = content.RELIC_RINGS
        ui.line(f"   An ancient relic: {n} stone rings on peg A. Move them all to peg C,")
        ui.line("   one at a time, never a larger ring on a smaller. (Towers of Hanoi)")
        moves = solve_relic(n, "A", "C", "B")                # recursion (needs rec-hanoi)
        ui.line(ui.colour(f"   You solve it in {len(moves)} moves (2^{n} - 1):", "cyan"))
        for mv in moves:
            ui.slow("     " + mv, delay=0.01)
        if not self.relic_solved:
            reward = make_item({"name": "Ring of Recursion", "value": 50, "kind": "Weapon", "damage": 8})
            self.hero.add_item(reward)
            self.hero.equip(reward)
            self.relic_solved = True
            ui.line(ui.colour(f"   The relic yields the {reward.name}! You equip it (power up).", "green"))
        ui.pause()

    # ---- oracle: recurring complexity drills -----------------------------------------
    def act_oracle(self) -> None:
        ui.line(ui.colour("   The Oracle of Growth shimmers into view and poses a riddle...", "magenta"))
        self.oracle_question()

    def oracle_question(self, q: dict | None = None) -> None:
        if q is None:
            q = content.BIGO_QUESTIONS[self.oracle_idx % len(content.BIGO_QUESTIONS)]
            self.oracle_idx += 1
        ui.line()
        ui.line("   " + ui.colour(q["prompt"], "bold"))
        for row in q.get("code", []):
            ui.line(ui.colour("       " + row, "grey"))
        for i, opt in enumerate(q["options"]):
            ui.line(f"       {i+1}) {opt}")
        raw = ui.ask("   answer > ").strip().lower()
        if raw.isdigit() and 1 <= int(raw) <= len(q["options"]):
            answer = q["options"][int(raw) - 1]
        else:
            answer = raw
        if is_correct(q, answer):
            ui.line(ui.colour("   Correct! " + q["why"], "green"))
            self.hero.gain_xp(6)
        else:
            ui.line(ui.colour(f"   Not quite. Answer: {q['answer']}", "red"))
            ui.line(ui.colour("   " + q["why"], "grey"))
        ui.pause()

    # ---- the Core: capstone + boss ---------------------------------------------------
    def core_sequence(self) -> None:
        if content.CORE in self.cleared:
            ui.line("   The Core is calm. The crystal pulses in perfect order.")
            ui.pause()
            return
        ui.line(ui.colour("   The ORDER-DRAGON rears up. 'Only the efficient may pass.'", "red"))
        ui.line()
        capstone = {
            "prompt": "To seal 10,000 cursed runes you may cast ONE sort. Which finishes fastest?",
            "options": ["merge_sort  (O(n log n))", "bubble_sort (O(n^2))", "they tie"],
            "answer": "merge_sort  (O(n log n))",
            "why": "At n=10000, n log n (~1.3e5) crushes n^2 (~1e8). Efficiency wins the fight.",
            "code": [],
        }
        ui.line(ui.colour("   [ CAPSTONE RIDDLE -- answer well and strike first ]", "yellow"))
        before_xp = self.hero.xp
        self.oracle_question(capstone)
        dragon = self.enemies[content.CORE]
        if self.hero.xp > before_xp:  # answered correctly -> soften the dragon
            ui.line(ui.colour("   Your insight cracks the dragon's scales -- it reels! (its guard drops)", "green"))
            dragon.take_damage(18)
        self.combat(dragon)
        if self.hero.is_alive and not dragon.is_alive:
            self.victory()

    # ---- endings ---------------------------------------------------------------------
    def victory(self) -> None:
        ui.clear()
        ui.line(ui.colour(art.VICTORY, "green"))
        ui.line(f"   {self.hero.name} reached Lv.{self.hero.level} with {self.hero.gold} gold.")
        ui.line("   You mastered OOP, recursion, sorting, graphs, traversal, and complexity.")
        ui.line()
        self.running = False

    def game_over(self) -> None:
        ui.clear()
        ui.line(ui.colour(art.GAME_OVER, "red"))
        ui.line("   The dungeon reclaims another algorithmist. Try again!")
        ui.line()
        self.running = False


def play() -> None:
    Game().start()
