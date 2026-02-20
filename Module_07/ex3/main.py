#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 10:47:52 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:41:52 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine


def main() -> None:
    """Demonstrate the game engine with factory and strategy patterns."""
    print("\n=== DataDeck Game Engine ===\n")

    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()
    engine = GameEngine(factory, strategy)
    engine.configure_engine()

    print("\nTurn execution:")
    engine.simulate_turn()
    # engine.simulate_turn()
    # engine.simulate_turn()

    print("\nGame Report:")
    print(engine.get_engine_status())

    print("\nAbstract Factory + Strategy Pattern: " +
          "Maximum flexibility achieved!")


if __name__ == '__main__':
    main()
