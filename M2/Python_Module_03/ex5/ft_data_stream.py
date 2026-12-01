import random
import typing

PLAYERS: list[str] = ["alice", "bob", "charlie", "dylan"]

ACTIONS: list[str] = [
    "run",
    "eat",
    "sleep",
    "grab",
    "move",
    "climb",
    "swim",
    "release",
    "use",
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        player = random.choice(PLAYERS)
        action = random.choice(ACTIONS)
        yield (player, action)


def consume_event(
    events: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        num = random.randrange(len(events))
        yield events.pop(num)


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    stream = gen_event()

    for i in range(0, 1000):
        player, action = next(stream)
        print(f"Event {i}: Player {player} did action {action}")

    events: list[tuple[str, str]] = []
    for _ in range(10):
        events.append(next(stream))
    print(f"Built list of 10 events: {events}")

    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")
