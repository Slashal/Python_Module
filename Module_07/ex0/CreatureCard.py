# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  CreatureCard.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/01/23 11:07:55 by hguesne         #+#    #+#               #
#  Updated: 2026/02/03 13:22:22 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex0.Card import Card, Types


class CreatureCard(Card):
    """Represent a creature card with attack and health attributes.

    Inherits from Card and adds combat capabilities.
    """
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        """Initialize a creature card.

        Args:
            name (str): The name of the creature card.
            cost (int): The mana cost to play the card.
            rarity (str): The rarity level of the card.
            attack (int): The attack power of the creature.
            health (int): The health points of the creature.
        """
        super().__init__(name, cost, rarity)
        self.__attack = attack
        self.__health = health
        self.__type = Types.CREATURE.value

    @property
    def _attack(self) -> int:
        return self.__attack

    @property
    def _type(self) -> str:
        return self.__type

    @property
    def health(self) -> int:
        return self.__health

    @health.setter
    def health(self, health: int) -> None:

        if health < 0:
            self.__health = 0
        else:
            self.__health = health

    def play(self, game_state: dict) -> dict:
        """Play the creature card if enough mana is available.

        Args:
            game_state (dict): Current game state containing mana information.

        Returns:
            dict: Result of playing the card with mana used and effect.
        """
        if self.is_playable(game_state['mana']) is True:
            game_state['mana'] = game_state['mana'] - self.cost
            return {'card played': self.name,
                    'mana used': self.cost,
                    'effect': 'Creature summoned to battlefield'}
        else:
            return {'status': 'Not enought mana'}

    def attack_target(self, targets: list) -> dict:
        """Attack one or more target creatures.

        Args:
            targets (list): List of target creatures to attack.

        Returns:
            dict: Combat results for each target with damage dealt.
        """
        result = {}
        damage_dealt = 0
        for target in targets:
            if self._attack >= target.health:
                isresolved = True
                damage_dealt = target.health
            else:
                isresolved = False
                damage_dealt = self._attack
            target.health = target.health - self._attack
            result[target.name] = (dict(attacker=self.name, target=target.name,
                                        damage_dealt=damage_dealt,
                                        combat_resolved=isresolved))
        return result

    def get_card_info(self) -> dict:
        """Return the complete creature card information.

        Returns:
            dict: Dictionary with name, cost, rarity, type, attack and health.
        """
        return {'name': self.name,
                'cost': self.cost,
                'rarity': self.rarity,
                'type': self.__type,
                'attack': self._attack,
                'health': self.__health}
