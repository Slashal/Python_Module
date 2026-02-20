# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  FantasyCardFactory.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 10:44:56 by hguesne         #+#    #+#               #
#  Updated: 2026/02/03 13:33:49 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex3.CardFactory import CardFactory
from ex0.Card import Card
from ex1.Deck import Data
import random


class FantasyCardFactory(CardFactory):
    """Factory for creating fantasy-themed cards and decks.

    Implements CardFactory to produce fantasy creatures, spells and artifacts.
    """
    def __init__(self) -> None:
        """Initialize the fantasy card factory with themed card pools."""
        self.name = 'FantasyCardFactory'
        self.data = Data()
        self.created = 0
        self.f_th = dict(creatures=['Fire Dragon', 'Goblin Warrior',
                                    'Ice Wizard', 'Forest Sprite'],
                         spells=['Lightning Bolt', 'Fireball',
                                 'Divine Light', 'Magic Missile'],
                         artifacts=['Mana Crystal', 'Staff of Elements'])

    def create_creature(self, name: str) -> Card:
        """Create a creature card by name.

        Args:
            name (str): The name of the creature to create.

        Returns:
            Card: The created creature card.
        """
        for creature in self.data.card['Creature']:
            if creature.name == name:
                return creature

    def create_spell(self, power: str) -> Card:
        """Create a spell card by name.

        Args:
            power (str): The name of the spell to create.

        Returns:
            Card: The created spell card.
        """
        for spell in self.data.card['Spell']:
            if spell.name == power:
                return spell

    def create_artifact(self, name: str) -> Card:
        """Create an artifact card by name.

        Args:
            name (str): The name of the artifact to create.

        Returns:
            Card: The created artifact card.
        """
        for artifact in self.data.card['Artifact']:
            if artifact.name == name:
                return artifact

    def create_themed_deck(self, size: int) -> dict:
        """Create a themed deck of fantasy cards.

        Args:
            size (int): The number of cards to include in the deck.

        Returns:
            dict: Dictionary containing the created deck with
            card descriptions.
        """
        deck = {}
        self.created = size
        count = 1
        deck_type = random.choices(['creatures', 'spells', 'artifacts'],
                                   weights=[6, 3, 2], k=size)

        for types in deck_type:
            if types == 'creatures':
                index = random.randint(0, len(self.f_th['creatures']) - 1)
                card = self.create_creature(self.f_th['creatures'][index])
                deck[f'Card {count}: {card.name}'] = card

            elif types == 'spells':
                index = random.randint(0, len(self.f_th['spells']) - 1)
                card = self.create_spell(self.f_th['spells'][index])
                deck[f'Card {count}: {card.name}'] = card

            elif types == 'artifacts':
                index = random.randint(0, len(self.f_th['artifacts']) - 1)
                card = self.create_artifact(self.f_th['artifacts'][index])
                deck[f'Card {count}: {card.name}'] = card
            count += 1
        return deck

    def get_supported_types(self) -> dict:
        """Get the supported fantasy card types.

        Returns:
            dict: Dictionary of supported fantasy themed card types.
        """
        return self.fantasy_theme
