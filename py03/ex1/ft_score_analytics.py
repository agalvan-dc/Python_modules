#!/usr/bin/python3
import sys


class NoNumericException(Exception):
    def __init__(self, value: str) -> None:
        super().__init__(f"Invalid parameter: '{value}'")


class EmptyArgsException(Exception):
    def __init__(self) -> None:
        super().__init__(
            "No scores provided. "
            "Usage: python3 ft_score_analytics.py <score1> <score2> ..."
        )


def ft_score_analytics() -> list[int]:
    n = len(sys.argv)
    scores: list[int] = []

    if n == 1:
        raise EmptyArgsException()

    i = 1
    while i < n:
        try:
            scores.append(int(sys.argv[i]))
        except ValueError:
            raise NoNumericException(sys.argv[i])
        i += 1

    return scores


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    try:
        scores = ft_score_analytics()
        print(f"Scores processed: {scores}")
        print(f"Total players: {len(scores)}")
        print(f"Total score: {sum(scores)}")
        print(f"Average score: {sum(scores) / len(scores)}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")
    except NoNumericException as e:
        print(e)
    except EmptyArgsException as e:
        print(e)
