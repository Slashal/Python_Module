#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_achievement_tracker.py                         :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:34:55 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:34:58 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def display_achievement(player: set, player_name: str) -> None:
    """Display all achievement for one player

    Args:
        player (set): all player's achievements
        player_name (str): player name
    """
    print(f"Player {player_name} achievements: {player}")


def display_achievement_rarity(common: set, rare: set) -> None:
    """Display all achievement by rarity

    Args:
        common (set): common achievements
        rare (set): rare achievements
    """
    print(f"Common to all players: {common}")
    print(f"Rare achievements (1 player): {rare}\n")


def main() -> None:
    """Manage and analyze player achievements using sets.

    Demonstrates set operations including union, intersection, and difference
    to analyze player achievements, identify common achievements, and find
    rare achievements unique to individual players.
    """
    # set achievement for each players
    alice = set(['first_kill', 'level_10', 'treasure_hunter', 'speed_demon'])
    bob = set(['first_kill', 'level_10', 'boss_slayer', 'collector'])
    charlie = set(['level_10', 'treasure_hunter', 'boss_slayer', 'speed_demon',
                   'perfectionist'])

    # Display each player's achievement
    print("=== Achievement Tracker System ===\n")
    display_achievement(alice, 'alice')
    display_achievement(bob, 'bob')
    display_achievement(charlie, 'charlie')

    # Display all achievement
    print("\n=== Achievement Analytics ===\n")
    achievement = charlie.union(bob, alice)
    print(f"All unique achievements: {achievement}")
    print(f"Total unique achievement: {len(achievement)}\n")

    # Display few achievement's stats
    common = charlie.intersection(bob, alice)
    rare = set()
    rare = rare.union(alice.difference(bob, charlie))
    rare = rare.union(bob.difference(alice, charlie))
    rare = rare.union(charlie.difference(alice, bob))
    display_achievement_rarity(common, rare)

    # Compare Alice's achievements with bob's achievement
    print(f"Alice vs Bob common: {alice.intersection(bob)}")
    print(f"Alice unique: {alice.difference(bob)}")
    print(f"Bob unique: {bob.difference(alice)}")


if __name__ == '__main__':
    main()
