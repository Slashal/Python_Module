#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 10:39:00 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:39:28 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex2.EliteCard import EliteCard
from ex2.Combatable import Combatable
from ex2.Magical import Magical
from ex0.CreatureCard import CreatureCard
from ex0.Card import Card, Rarity
from ex0.main import display_attack


def elite_capability() -> None:
    """Display the available methods from Card, Combatable and Magical."""
    print("EliteCard capabilities:")
    methodList = [method for method in Card.__dict__ if
                  callable(getattr(Card, method)) and method != '__init__']
    print("- Card:", methodList)
    methodList = [method for method in Combatable.__dict__
                  if callable(getattr(Combatable, method)) and method]
    print("- Combatable:", methodList)
    methodList = [method for method in Magical.__dict__
                  if callable(getattr(Magical, method)) and method]
    print("- Magical:", methodList)


def main() -> None:
    """Demonstrate the elite card system with multiple interfaces."""
    print("\n=== DataDeck Ability System ===\n")
    game_stats = dict(mana=4)
    card = EliteCard('Arcane Warrior', 4, Rarity.LEGENDARY.value,
                     5, 7, 3, 'melee', 3)
    enemy = CreatureCard("Enemy", 2, Rarity.RARE.value, 5, 7)
    enemy1 = CreatureCard("Enemy1", 2, Rarity.RARE.value, 5, 7)
    enemy2 = CreatureCard("Enemy2", 2, Rarity.RARE.value, 5, 7)
    elite_capability()

    print("\nPlaying Arcane Warrior (Elite Card):\n")
    print("Combat phase:")
    result = card.attack([enemy])
    display_attack(result)
    print("Defense result:", card.defend(enemy._attack))

    print("\nMagic phase:")
    print("Spell cast:", card.cast_spell('Fireball', [enemy1, enemy2]))
    print("Mana channel:", card.channel_mana(game_stats['mana']))

    print("\nMultiple interface implementation successful!")


if __name__ == '__main__':
    main()
