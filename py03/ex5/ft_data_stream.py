#!/usr/bin/python3

import random
import typing


def consume_event(event_list:
                  list[tuple[str, str]]) -> typing.Generator[
                      tuple[str, str], None, None]:
    while len(event_list) > 0:
        rand = random.choice(event_list)
        event_list.remove(rand)
        yield rand


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players = ["caperale", "albrodri", "stelescu", "salonso", "agalvan"]
    actions = ["run", "move", "climb", "swim",
               "build a 3D printer", "sleep", "grab", "release"]

    while True:
        event = (random.choice(players), random.choice(actions))
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    event_generator = gen_event()

    for i in range(0, 1000):
        player, action = next(event_generator)
        print(f"Event {i}: Player {player} did action {action}")

    event_list = [next(event_generator) for _ in range(10)]
    print(f"Built list of {len(event_list)} events: {event_list}")

    for ev in consume_event(event_list):
        print(f"Got event from list: {ev}")
        print(f"Still remains in list: {event_list}")


if __name__ == "__main__":
    main()
