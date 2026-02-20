# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  TournamentCard.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 11:24:36 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:55:10 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    """Represent a card that can fight and evolve in tournament ranking."""

    def __init__(self, name: str, cost: int, rarity: str, attack: int,
                 health: int, defense: int, rating: int, card_id: str) -> None:
        """Initialize a tournament card with combat and ranking data.

        Args:
            name (str): Display name of the card.
            cost (int): Mana cost required to play the card.
            rarity (str): Rarity label of the card.
            attack (int): Base attack value.
            health (int): Base health value.
            defense (int): Defense value used to reduce incoming damage.
            rating (int): Initial tournament rating.
            card_id (str): Unique identifier used on the platform.
        """
        super().__init__(name, cost, rarity)
        self.__attack = attack
        self.__health = health
        self.__defense = defense
        self.__card_id = card_id
        self.__rating = rating
        self.__win = 0
        self.__losses = 0

    @property
    def health(self) -> int:
        """Return the current health value."""
        return self.__health

    @property
    def _attack(self) -> int:
        """Return the attack value used for combat calculations."""
        return self.__attack

    @property
    def defense(self) -> int:
        """Return the defense value used to mitigate damage."""
        return self.__defense

    @property
    def rating(self) -> int:
        """Return the current tournament rating."""
        return self.__rating

    @rating.setter
    def rating(self, rating: int) -> None:
        """Set the tournament rating while enforcing a non-negative value."""
        if rating >= 0:
            self.__rating = rating
        else:
            self.__rating = 0
            print("Rating cannot be negative")

    @property
    def card_id(self) -> str:
        """Return the unique platform identifier of the card."""
        return self.__card_id

    def play(self, game_state: dict) -> dict:
        """Play the card if enough mana is available.

        Args:
            game_state (dict): The current game state containing mana.

        Returns:
            dict: A summary of the action or a failure status.
        """
        if self.is_playable(game_state['mana']) is True:
            game_state['mana'] = game_state['mana'] - self.cost
            return {'card played': self.name,
                    'mana used': self.cost,
                    'effect': 'Tournament Card summoned to battlefield'}
        else:
            return {'status': 'Not enought mana'}

    def attack(self, targets: list) -> dict:
        """Attack one or more targets and report combat outcomes.

        Args:
            targets (list): A list of target entities with health.

        Returns:
            dict: Per-target combat details for this attack action.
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
        """Resolve incoming damage against this card defense.

        Args:
            incoming_damage (int): Raw damage before mitigation.

        Returns:
            dict: A combat report with taken and blocked damage.
        """
        damage_taken = incoming_damage - self._defense
        if damage_taken < 0:
            damage_taken = 0

        if damage_taken < self.health:
            still_alive = True
        else:
            still_alive = False

        return dict(defender=self.name, damagae_taken=damage_taken,
                    damage_blocked=incoming_damage-damage_taken,
                    still_alive=still_alive)

    def get_combat_stats(self) -> dict:
        """Return the combat profile of the card.

        Returns:
            dict: Attack, health, defense, and combat metadata.
        """
        return dict(attack=self._attack, health=self.health,
                    defense=self._defense, type=self._type,
                    combat_type=self._combat_type)

    def calculate_rating(self) -> int:
        """Compute the rating gain baseline from match history.

        Returns:
            int: Rating amount used for win/loss updates.
        """
        base = 15
        modif = (self.__losses - self.__win) * 10
        if modif > 50:
            modif = 50
        elif modif < -50:
            modif = -50
        reward = base * (1 + (modif / 100))
        return int(round(reward, 0))

    def update_wins(self, wins: int) -> None:
        """Register wins and increase rating accordingly.

        Args:
            wins (int): Number of wins to add.
        """
        self.__win += wins
        while wins != 0:
            self.rating += self.calculate_rating()
            wins -= 1

    def update_losses(self, losses: int) -> None:
        """Register losses and decrease rating accordingly.

        Args:
            losses (int): Number of losses to add.
        """
        self.__losses += losses
        while losses != 0:
            result = self.calculate_rating()
            modif = result - 15
            result = result + modif
            self.rating -= result
            losses -= 1

    def get_rank_info(self) -> dict:
        """Return current win/loss record information.

        Returns:
            dict: Stored ranking counters for this card.
        """
        return dict(win=self.__win,
                    loose=self.__losses)
