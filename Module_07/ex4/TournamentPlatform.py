# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  TournamentPlatform.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 11:25:32 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:52:46 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex4.TournamentCard import TournamentCard


class TournamentPlateform:
    """Manage card registration, matches, and leaderboard reporting."""

    def __init__(self) -> None:
        """Initialize an empty active tournament platform."""
        self.data = {}
        self.total_card = 0
        self.match_played = 0
        self.status = 'active'

    def register_card(self, card: TournamentCard) -> str:
        """Register a card on the platform and return a summary.

        Args:
            card (TournamentCard): The tournament card to register.

        Returns:
            str: A formatted string with card interface and rank data.
        """
        self.data[card.card_id] = card
        self.total_card += 1
        info = card.get_rank_info()
        parent = card.__class__.__bases__

        return f"{card.name} (ID: {card.card_id})\n" +\
               f"- Interface: {[nam.__name__ for nam in parent]}\n" +\
               f"- Rating: {card.rating}\n" +\
               f"- Record: {info["win"]} - {info["loose"]}"

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        """Run a match simulation between two registered cards.

        Args:
            card1_id (str): Identifier of the first card.
            card2_id (str): Identifier of the second card.

        Returns:
            dict: Winner and loser identifiers with updated ratings.
        """
        card1_health = self.data[card1_id].health
        card2_health = self.data[card2_id].health
        card1_attack = self.data[card1_id]._attack \
            - self.data[card2_id].defense
        card2_attack = self.data[card2_id]._attack \
            - self.data[card1_id].defense

        while card1_health > 0 and card2_health > 0:
            card2_health -= card1_attack
            if card2_health < 0:
                break
            card1_health -= card2_attack
        self.match_played += 1

        if card1_health <= 0:
            self.data[card1_id].update_losses(1)
            self.data[card2_id].update_wins(1)
            return dict(winner=card2_id, loser=card1_id,
                        winner_rating=self.data[card2_id].rating,
                        loser_rating=self.data[card1_id].rating)
        else:
            self.data[card2_id].update_losses(1)
            self.data[card1_id].update_wins(1)
            return dict(winner=card1_id, loser=card2_id,
                        winner_rating=self.data[card1_id].rating,
                        loser_rating=self.data[card2_id].rating)

    def get_leaderboard(self) -> list:
        """Build the ranking list sorted by descending rating.

        Returns:
            list: Ordered leaderboard entries as formatted strings.
        """
        result = []
        index = 1
        card = self.data.values()
        sort_card = sorted(card, key=lambda card: card.rating, reverse=True)
        for card in sort_card:
            info = card.get_rank_info()
            result.append(f"{index}. {card.name} - Rating: {card.rating} " +
                          f"({info['win']} - {info['loose']})")
            index += 1
        return result

    def generate_tournament_report(self) -> dict:
        """Generate a high-level report of platform statistics.

        Returns:
            dict: Card count, matches played, average rating, and status.
        """
        total = 0
        for card in self.data.values():
            total += card.rating
        avg = total / self.total_card
        avg = round(avg, 1)
        return dict(total_cards=2, match_played=self.match_played,
                    avg_rating=avg, plateform_status=self.status)
