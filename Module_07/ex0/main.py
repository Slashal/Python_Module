#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/01/23 11:08:04 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:34:00 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex0.Card import Rarity
from ex0.CreatureCard import CreatureCard


def display_attack(result_att: dict) -> None:
    """Display the attack results.

    Args:
        result_att (dict): Dictionary containing attack information.
    """
    print("Attack result:", end=' ')
    for att in result_att.values():
        print(att)


def main() -> None:
    """Test the Card and CreatureCard classes functionality."""

    card = CreatureCard('Fire Dragon', 5, Rarity.LEGENDARY.value, 7, 5)
    card2 = CreatureCard('Goblin Warrior', 5, Rarity.COMMON.value, 1, 5)
    card3 = CreatureCard('Turtle', 5, Rarity.RARE.value, 0, 15)
    game_stats = {'mana': 6}

    print("=== DataDeck Card Foundation ===\n")
    print("Testing Abstract Base Class Design:\n")
    print("CreatureCard Info:")
    print(card.get_card_info())

    print(f"\nPlaying Fire Dragon with {game_stats['mana']} mana available:")
    print("Playable:", card.is_playable(game_stats['mana']))
    print('Play result:', card.play(game_stats))

    print("\nFire Dragon attacks Goblin Warrior:")
    print(f"Goblin Warrior health: {card2.health}")

    result = card.attack_target([card2])
    display_attack(result)

    print(f"Goblin Warrior health: {card2.health}")

    print("\nFire Dragon attacks Turtle:")
    print(f"Turtle health: {card3.health}")
    result = card.attack_target([card3])
    display_attack(result)
    print(f"Turtle health: {card3.health}")

    print(f"\nTesting insufficient mana ({game_stats['mana']} available):")
    print("Playable:", card.is_playable(game_stats['mana']))

    print("\nAbstract pattern successfully demonstrated!")


if __name__ == '__main__':
    main()
