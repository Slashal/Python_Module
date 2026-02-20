#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 11:03:20 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:53:06 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex4.TournamentPlatform import TournamentPlateform
from ex4.TournamentCard import TournamentCard
from ex0.Card import Rarity


def main() -> None:
    """Run a short tournament scenario with two sample cards."""
    print("\n=== DataDeck Tournament Platform ===\n")
    forty_two = TournamentPlateform()

    print("Registering Tournament Cards...\n")
    card1 = TournamentCard('Fire Dragon', 5, Rarity.LEGENDARY.value,
                           7, 5, 2, 1200, 'dragon_001')
    print(forty_two.register_card(card1))

    print()

    card2 = TournamentCard('Ice Wizard', 4, Rarity.RARE.value,
                           3, 4, 1, 1150, 'wizard_001')
    print(forty_two.register_card(card2))

    print("\nCreating tournament match...")
    print("Match result:",
          forty_two.create_match(card1.card_id, card2.card_id))

    print("\nTournament Leaderboard")
    leaderboard = forty_two.get_leaderboard()
    for leader in leaderboard:
        print(leader)

    print("\nPlatform Report:")
    print(forty_two.generate_tournament_report())

    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()
