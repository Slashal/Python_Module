# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  EliteCard.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 10:39:53 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:38:47 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex2.Combatable import Combatable
from ex2.Magical import Magical
from ex0.Card import Card, Types
from ex1.Deck import Data


class EliteCard(Card, Combatable, Magical):
    """Represent an elite card with combat and magical abilities.

    Inherits from Card and implements both Combatable and Magical interfaces.
    """
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int, defense: int,
                 combat_type: str, mana_channel: int) -> None:
        """Initialize an elite card with combat and magical attributes.

        Args:
            name (str): The name of the elite card.
            cost (int): The mana cost to play the card.
            rarity (str): The rarity level of the card.
            attack (int): The attack power of the card.
            health (int): The health points of the card.
            defense (int): The defense value of the card.
            combat_type (str): The type of combat (melee, ranged, etc.).
            mana_channel (int): The mana channeling capacity.
        """
        super().__init__(name, cost, rarity)
        self.__attack = attack
        self.__health = health
        self.__defense = defense
        self.__type = Types.ELITE_CARD.value
        self.__combat_type = combat_type
        self.__mana_channel = mana_channel

    @property
    def _combat_type(self) -> str:
        return self.__combat_type

    @property
    def _attack(self) -> int:
        return self.__attack

    @property
    def _defense(self) -> int:
        return self.__defense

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
        """Play the elite card if enough mana is available.

        Args:
            game_state (dict): Current game state containing mana information.

        Returns:
            dict: Result of playing the card with mana used and effect.
        """
        if self.is_playable(game_state['mana']) is True:
            game_state['mana'] = game_state['mana'] - self.cost
            return {'card played': self.name,
                    'mana used': self.cost,
                    'effect': 'Elite summoned to battlefield'}
        else:
            return {'status': 'Not enought mana'}

    def attack(self, targets: list) -> dict:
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

    def defend(self, incoming_damage: int) -> dict:
        """Defend against incoming damage using defense stat.

        Args:
            incoming_damage (int): The amount of incoming damage.

        Returns:
            dict: Defense result with damage taken, blocked and
            survival status.
        """
        damage_taken = incoming_damage - self._defense
        if damage_taken < 0:
            damage_taken = 0
        elif damage_taken < self.health:
            still_alive = True
        else:
            still_alive = False

        return dict(defender=self.name, damagae_taken=damage_taken,
                    damage_blocked=incoming_damage-damage_taken,
                    still_alive=still_alive)

    def get_combat_stats(self) -> dict:
        """Get the combat statistics of the elite card.

        Returns:
            dict: Dictionary with attack, health, defense, type and
            combat type.
        """
        return dict(attack=self._attack, health=self.health,
                    defense=self._defense, type=self._type,
                    combat_type=self._combat_type)

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        """Cast a spell on target creatures.

        Args:
            spell_name (str): The name of the spell to cast.
            targets (list): List of target creatures to affect.

        Returns:
            dict: Spell casting result with caster, spell, targets and
            mana used.
        """
        data = Data()
        for spell in data.card['Spell']:
            if spell.name == spell_name:
                cost = spell.cost

        target = [target.name for target in targets]
        return dict(caster=self.name, spell=spell_name, targets=target,
                    mana_used=cost)

    def channel_mana(self, amount: int) -> dict:
        """Channel additional mana to increase available mana pool.

        Args:
            amount (int): The base amount of mana to enhance.

        Returns:
            dict: Dictionary with channeled mana bonus and total mana.
        """
        mana_channeled = amount + self.__mana_channel
        return dict(channeled=self.__mana_channel, total_mana=mana_channeled)

    def get_magic_stats(self) -> dict:
        """Get the magical statistics of the elite card.

        Returns:
            dict: Dictionary with mana channeling capacity.
        """
        return dict(mana_channeling=self.__mana_channel)
