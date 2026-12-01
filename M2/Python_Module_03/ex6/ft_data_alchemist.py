import random


PLAYERS: list[str] = ["Alice", "bob", "Charlie", "dylan", "Emma", "Gregory",
                      "john", "kevin", "Liam"]

if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    print(" ")

    print(f"Initial list of players: {PLAYERS}")

    players_capital: list[str] = [name.capitalize() for name in PLAYERS]
    print(f"New list with all names capitalized: {players_capital}")

    players_only_capital: list[str] = [
        name for name in PLAYERS if name == name.capitalize()
    ]
    print(f"New list of capitalized names only: {players_only_capital}")
    print(" ")

    score: dict[str, int] = {
        name: random.randint(1, 1000) for name in players_capital
    }
    print(f"Score dict: {score}")

    average: float = round(sum(score.values()) / len(score), 2)
    print(f"Score average is {average}")

    high: dict[str, int] = {
        name: points for name, points in score.items() if points > average
    }
    print(f"High scores: {high}")
