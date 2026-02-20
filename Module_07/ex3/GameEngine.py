# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  GameEngine.py                                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 10:45:40 by hguesne         #+#    #+#               #
#  Updated: 2026/02/03 13:34:03 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex1.SpellCard import SpellCard
from ex0.CreatureCard import CreatureCard
from ex0.Card import Rarity
from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:
    """Game engine that manages card battles using factory
    and strategy patterns."""
    def __init__(self, factory: CardFactory, strategy: GameStrategy) -> None:
        """Initialize the game engine with a factory and strategy.

        Args:
            factory (CardFactory): The card factory for creating cards.
            strategy (GameStrategy): The game strategy for turn execution.
        """
        self.__battlefield = []
        self.__deck = {}
        self.__turn = 0
        self.__factory = factory
        self.__strategy = strategy
        self.__total_damage = 0
        self.__action = {}

    def configure_engine(self) -> None:
        """Configure the game engine with battlefield and deck."""
        print("Configuring Fantasy Card Game...")
        game_stats = dict(mana=10)
        enemy = CreatureCard("Enemy", 2, Rarity.RARE.value, 5, 7)
        enemy2 = CreatureCard("Enemy2", 2, Rarity.COMMON.value, 5, 2)
        spell = SpellCard("Enemy3", 2, Rarity.COMMON.value, "Do an effect")

        print("Factory:", self.__factory.name)
        print("Strategy:", self.__strategy.name)
        print("\nAvailable types:", self.__factory.f_th)

        self.__battlefield = [game_stats, [enemy, enemy2, spell]]
        self.__deck = self.__factory.create_themed_deck(5)

    def simulate_turn(self) -> None:
        """Simulate a single turn of the game using the current strategy."""
        print("\nSimulating aggressive turn...")
        self.__turn += 1
        hand = [card for card in self.__deck.values()]
        display_hand = [f"{card.name} ({card.cost})"
                        for card in self.__deck.values()]
        print("Hand:", display_hand)
        print("\nStrategy:", self.__strategy.name)
        self.__action = self.__strategy.execute_turn(hand, self.__battlefield)

        if self.__action is None:
            return

        for card_to_remove in self.__action['card_played']:
            for hands, cards in self.__deck.items():
                if cards.name == card_to_remove:
                    del self.__deck[hands]
                    break

        for enemy in self.__battlefield[1]:
            if isinstance(enemy, CreatureCard):
                if enemy.health == 0:
                    self.__battlefield[1].remove(enemy)

        print("Action:", self.__action)
        self.__total_damage += self.__action['damage_dealt']

    def get_engine_status(self) -> None:
        """Get the current status of the game engine.

        Returns:
            dict: Dictionary with turns simulated, strategy used,
            total damage and cards created.
        """
        return dict(turns_simulated=self.__turn,
                    strategy_used=self.__strategy.name,
                    total_damage=self.__total_damage,
                    card_created=self.__factory.created)
