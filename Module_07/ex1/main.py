#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/01/23 11:08:35 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:37:35 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex1.Deck import Deck, Data
from ex1.SpellCard import SpellCard
import random


def set_deck(name: str) -> Deck:
    """Create and populate a deck with random cards.

    Args:
        name (str): Deck's name

    Returns:
        Deck: A populated deck with 10 random cards.
    """
    print("Building deck with different card types...")

    deck_player = Deck(name)
    data = Data()
    list_type = ['Creature', 'Spell', 'Artifact']
    cat = random.choices(list_type, weights=[6, 3, 2], k=10)

    for types in cat:
        index = len(data.card[types]) - 1
        deck_player.add_card(data.card[types][random.randint(0, index)])

    return deck_player


def spell_card_effect(spell: SpellCard, targets: list) -> bool:
    """Apply a spell card effect to target creatures.

    Args:
        spell (SpellCard): The spell card to apply.
        targets (list): List of target creatures to affect.

    Returns:
        bool: True if the effect was successfully applied.
    """
    data_spell = {'Lightning Bolt': 3}
    for spells, damage in data_spell.items():
        if spell.name == spells:
            for target in targets:
                print(f"Before: Target: {target.name} Health: {target.health}")
                target.health -= damage
                print(f"After: Target: {target.name} Health: {target.health}")
    return True


def display_hand(hand: list) -> None:
    """Display all cards in the player's hand.

    Args:
        hand (list): List of cards in the player's hand.
    """
    i = 1
    print()
    for card in hand:
        print(f"{i}- \"{card.name}\" cost {card.cost} mana")
        i += 1


def main_subject() -> None:
    """Demonstrate basic deck building and card playing functionality."""
    game_states = {'mana': 10}
    print("\n=== DataDeck Deck Builder ===\n")
    player_deck = set_deck('Player 1')
    print(player_deck.get_deck_stats())
    print("\nDrawing and playing cards:\n")

    card = player_deck.draw_card()
    print(f"Drew: {card.name} ({card._type})")
    print(f"Play result: {card.play(game_states)}\n")

    card = player_deck.draw_card()
    print(f"Drew: {card.name} ({card._type})")
    print(f"Play result: {card.play(game_states)}\n")

    card = player_deck.draw_card()
    print(f"Drew: {card.name} ({card._type})")
    print(f"Play result: {card.play(game_states)}\n")

    print("Polymorphism in action: Same interface, different card behaviors!")


def main_advanced() -> None:
    """Run an interactive game session with card management."""
    hand = []
    game_state = {'mana': 10}
    player = set_deck('Player 1')

    print("Drew 5 cards to compose your hand:")

    while len(hand) < 5:
        hand.append(player.draw_card())

    display_hand(hand)

    while True:

        try:
            print(f"Commands : 1-{len(hand)} to play a card | \'draw\' " +
                  "to drew a card | \'mana\' to refill 1 mana | \'exit\'" +
                  " to close the program")
            choice = input("Which action would you do ? " +
                           f"(Mana available: {game_state['mana']})\n")
            if choice == 'exit':
                return
            elif choice == 'mana':
                game_state['mana'] += 1
            elif choice == 'draw':
                hand.append(player.draw_card())
            else:
                if hand[int(choice) - 1].is_playable(game_state['mana'])\
                        is True:
                    print("\nPlay result",
                          hand[int(choice) - 1].play(game_state))
                    hand.remove(hand[int(choice) - 1])
                else:
                    print("\nPlay result",
                          hand[int(choice) - 1].play(game_state))

        except (ValueError, IndexError):
            print(f"Please choose between 1 and {len(hand)}")
        display_hand(hand)


if __name__ == '__main__':
    main_subject()
    # main_advanced()
