#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_data_stream.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 05:03:17 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 05:04:10 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import random
import time
from typing import Generator


def ft_prime() -> Generator[int, None, None]:
    """Generator yielding prime number

    Yields:
        Generator[int, None, None]: prime number
    """

    a = 1
    while True:
        count = 0
        for i in range(1, a + 1):
            if (a % i) == 0:
                count += 1

        if count == 2:
            yield a
        a += 1


def ft_fibonacci() -> Generator[int, None, None]:
    """Generator yielding fibonacci number

    Yields:
        Generator[int, None, None]: fibonacci number
    """

    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def stream_analitycs(stats: list) -> None:
    """Display differents stats

    Args:
        stats (list): All stats in list format
    """

    print("=== Stream Analytics ===")
    print(f"Total events processed: {stats[0]}")
    print(f"High-level players (10+): {stats[1]}")
    print(f"Treasure events: {stats[2]}")
    print(f"Level-up events: {stats[3]}")


def event_generator(player: list, event: list,
                    nb_event: int) -> Generator[str, None, None]:
    """Generate all event with random

    Yields:
        Generator[str, None, None]: the event and what happened
    """

    high_level = 0
    treasure_event = 0
    level_up_event = 0

    for i in range(1, nb_event + 1):
        event_number = random.randint(0, len(event) - 1)
        id_player = random.randint(1, len(player) - 1)

        if event[event_number] == 'leveled up':
            level_up(player[id_player])
            level_up_event += 1

        elif event[event_number] == 'found treasure':
            treasure_event += 1

        if player[id_player]['level'] > 10:
            high_level += 1

        yield f"Event {i}: Player {player[id_player]['name']} \
(level {player[id_player]['level']}) {event[event_number]}"

    stats = [nb_event, high_level, treasure_event, level_up_event]
    print()
    stream_analitycs(stats)
    print()


def level_up(player: list) -> None:
    """ Adds one to the player's level

    Args:
        player (list): Player list with is name and level
    """

    player['level'] += 1


def main() -> None:
    """Process game event stream with generator demonstrations.

    Generates and processes 1000 random game events for multiple players,
    displaying event processing performance metrics and demonstrating
    Fibonacci and prime number generators with lazy evaluation.
    """
    print("=== Game Data Stream Processor ===\n")
    nb_event = 1000
    print(f"Processing {nb_event} game events...")

    player = [
        {'name': 'alice', 'level': 5},
        {'name': 'bob', 'level': 12},
        {'name': 'diana', 'level': 8},
        {'name': 'romain', 'level': 42}
    ]

    event = ['killed monster', 'found treasure', 'leveled up', 'died',
             'killed by boss monster', 'has found new adventurers',
             'killed a boss', 'got lost', 'leveled up', 'falls asleep']

    start = time.process_time()
    level = event_generator(player, event, nb_event)
    i = 0

    for text in level:
        if i < 3:
            print(text)
        i += 1

    end = time.process_time()
    processing_time = round(end-start, 5)
    print("Memory usage: Constant (streaming)")
    print(f"Processing time: {processing_time} seconds")

    print("\n=== Generator Demonstration ===")

    fibonacci_limit = 10
    fibonacci_number = ft_fibonacci()
    print("Fibonacci sequence (first 10):", end=' ')

    for number in range(fibonacci_limit):
        if number < fibonacci_limit - 1:
            print(next(fibonacci_number), end=", ")
        else:
            print(next(fibonacci_number))

    prime_limit = 5
    prime_number = ft_prime()
    print("Prime numbers (first 5):", end=" ")

    for number in range(prime_limit):
        if number < prime_limit - 1:
            print(next(prime_number), end=", ")
        else:
            print(next(prime_number))


if __name__ == '__main__':
    main()
