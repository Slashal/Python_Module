# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  AggressiveStrategy.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 10:43:55 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:40:21 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex3.GameStrategy import GameStrategy
from ex0.CreatureCard import CreatureCard
from ex0.Card import Rarity
import random


class AggressiveStrategy(GameStrategy):
    def __init__(self) -> None:
        """Initialize the aggressive strategy."""
        self.name = 'AggressiveStrategy'

    def execute_turn(self, hand: list, battlefield: list) -> dict:
        """Execute an aggressive turn strategy.

        Args:
            hand (list): List of cards available in the player's hand.
            battlefield (list): Current battlefield state with mana
            and enemies.

        Returns:
            dict: Action summary with cards played, mana used and damage dealt.
        """
        play_card = CreatureCard("John Doe", 20, Rarity.RARE.value, 20, 20)
        action = {}
        damage_dealt = 0

        if len(hand) == 0:
            print("Please draw a new card, your hand is empty")
            return

        for card in hand:
            if card.cost < play_card.cost and isinstance(card, CreatureCard):
                play_card = card

        if play_card.name == 'John Doe':
            play_card = random.choice(hand)

        play = play_card.play(battlefield[0])

        if play == "Not enought mana to play this card":
            print(play)
            return

        target = self.prioritize_targets(battlefield[1])
        action['card_played'] = [play_card.name]
        action['mana_used'] = play_card.cost

        if isinstance(play_card, CreatureCard):
            action['targets_attacked'] = [targets.name for targets in target]
            attack = play_card.attack_target(target)
            for targ in attack.values():
                damage_dealt += targ['damage_dealt']
        action['damage_dealt'] = damage_dealt
        return action

    def get_strategy_name(self) -> str:
        """Get the name of the strategy.

        Returns:
            str: The strategy name.
        """
        return self.name

    def prioritize_targets(self, available_targets: list) -> list:
        """Prioritize creature targets for attack.

        Args:
            available_targets (list): List of potential targets.

        Returns:
            list: Filtered list of creature targets.
        """
        return [target for target in available_targets
                if isinstance(target, CreatureCard)]
