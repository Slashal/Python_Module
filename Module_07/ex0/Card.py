# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Card.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/01/23 11:07:46 by hguesne         #+#    #+#               #
#  Updated: 2026/02/03 13:21:13 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from abc import ABC, abstractmethod
from enum import Enum


class Types(Enum):

    TOURNAMENT_CARD = 'Tournament Card'
    ELITE_CARD = 'Elite Card'
    CREATURE = 'Creature'
    ARTIFACT = 'Artifact'
    SPELL = 'Spell'


class Rarity(Enum):

    LEGENDARY = 'Legendary'
    RARE = 'Rare'
    UNCOMMON = 'Uncommon'
    COMMON = 'Common'


class Card(ABC):

    list = []

    def __init__(self, name: str, cost: int, rarity: str) -> None:

        self.__name = name
        self.__cost = cost
        self.__rarity = rarity

    @property
    def name(self) -> str:
        return self.__name

    @property
    def cost(self) -> int:
        return self.__cost

    @property
    def rarity(self) -> str:
        return self.__rarity

    @abstractmethod
    def play(self, game_state: dict) -> dict:
        pass

    def get_card_info(self) -> dict:
        """Return the card information.

        Returns:
            dict: Dictionary containing the name, cost and rarity.
        """
        return {'name': self.name,
                'cost': self.cost,
                'rarity': self.rarity}

    def is_playable(self, available_mana: int) -> bool:
        """Check if the card can be played with the available mana.

        Args:
            available_mana (int): The available mana to play the card.

        Returns:
            bool: True if the available mana is sufficient, False otherwise.
        """
        if available_mana >= self.cost:
            return True
        else:
            return False
