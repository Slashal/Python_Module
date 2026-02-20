# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ArtifactCard.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/01/23 11:06:41 by hguesne         #+#    #+#               #
#  Updated: 2026/02/03 13:23:18 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex0.Card import Card, Types


class ArtifactCard(Card):
    """Represent an artifact card with durability and special effects.

    Inherits from Card and adds artifact-specific attributes.
    """
    def __init__(self, name: str, cost: int, rarity: str,
                 durability: int, effect: str) -> None:
        """Initialize an artifact card.

        Args:
            name (str): The name of the artifact card.
            cost (int): The mana cost to play the card.
            rarity (str): The rarity level of the card.
            durability (int): The durability points of the artifact.
            effect (str): The special effect description.
        """
        super().__init__(name, cost, rarity)
        Card.list.append(self)
        self.__durability = durability
        self.__effect = effect
        self.__type = Types.ARTIFACT.value

    @property
    def durability(self) -> int:
        return self.__durability

    @property
    def _type(self) -> str:
        return self.__type

    @property
    def effect(self) -> str:
        return self.__effect

    @durability.setter
    def durability(self, durability: int) -> int:

        if self.__durability > 0:
            self.__durability = durability
        else:
            self.__durability = 0

    def play(self, game_state: dict) -> dict:
        """Play the artifact card if enough mana is available.

        Args:
            game_state (dict): Current game state containing mana information.

        Returns:
            dict: Result of playing the card with mana used and effect.
        """
        if self.is_playable(game_state['mana']) is True:
            game_state['mana'] = game_state['mana'] - self.cost
            return {'card played': self.name,
                    'mana used': self.cost,
                    'effect': self.effect}
        else:
            return "Not enought mana to play this card"

    def activate_ability(self) -> dict:
        """Activate the artifact's special ability.

        Returns:
            dict: Dictionary with artifact name, durability and effect.
        """
        return {'name': self.name,
                'durability': self.durability,
                'effect': self.effect}
