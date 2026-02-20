# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  SpellCard.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/01/23 11:08:55 by hguesne         #+#    #+#               #
#  Updated: 2026/02/03 13:27:49 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex0.Card import Card, Types


class SpellCard(Card):
    """Represent a spell card with a specific effect type.

    Inherits from Card and adds spell-specific capabilities.
    """
    def __init__(self, name: str, cost: int, rarity: str,
                 effect_type: str) -> None:
        """Initialize a spell card.

        Args:
            name (str): The name of the spell card.
            cost (int): The mana cost to play the card.
            rarity (str): The rarity level of the card.
            effect_type (str): The type of effect (damage, heal, buff, etc.).
        """
        super().__init__(name, cost, rarity)
        self.__effect_type = effect_type
        self.__type = Types.SPELL.value
        self.__remove = False

    @property
    def effect_type(self) -> str:
        return self.__effect_type

    @property
    def _type(self) -> str:
        return self.__type

    def play(self, game_state: dict) -> dict:
        """Play the spell card if enough mana is available.

        Args:
            game_state (dict): Current game state containing mana information.

        Returns:
            dict: Result of playing the spell with mana used and effect type.
        """
        if self.is_playable(game_state['mana']) is True:
            game_state['mana'] -= self.cost
            return {'card played': self.name,
                    'mana used': self.cost,
                    'effect': self.effect_type}
        else:
            return "Not enought mana to play this card"

    def resolve_effect(self, targets: list) -> dict:
        """Resolve the spell effect on target creatures.

        Args:
            targets (list): List of target dictionaries to affect.

        Returns:
            dict: Dictionary with updated health values for each target.
        """
        result = {}
        for target in targets:
            target['health'] -= self.effect
            result[target] = target['health']

        return result
