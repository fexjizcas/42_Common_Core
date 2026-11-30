import random

ALL_ACHIEVEMENTS: list[str] = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    amount = random.randint(1, len(ALL_ACHIEVEMENTS))
    chosen = random.sample(ALL_ACHIEVEMENTS, amount)
    return set(chosen)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    print(" ")

    names = ["Alice", "Bob", "Charlie", "Dylan"]
    players: dict[str, set[str]] = {}
    for name in names:
        players[name] = gen_player_achievements()
        print(f"Player {name}: {players[name]}")
    print(" ")

    all_distinct: set[str] = set()
    for achievements in players.values():
        all_distinct = all_distinct.union(achievements)
    print(f"All distinct achievements: {all_distinct}")
    print(" ")

    common: set[str] = set(ALL_ACHIEVEMENTS)
    for achievements in players.values():
        common = common.intersection(achievements)
    print(f"Common achievements: {common}")
    print(" ")

    for name, achievements in players.items():
        others: set[str] = set()
        for other_name, other_achievements in players.items():
            if other_name != name:
                others = others.union(other_achievements)
        unique = achievements.difference(others)
        print(f"Only {name} has: {unique}")
    print(" ")

    master_set: set[str] = set(ALL_ACHIEVEMENTS)
    for name, achievements in players.items():
        missing = master_set.difference(achievements)
        print(f"{name} is missing: {missing}")
