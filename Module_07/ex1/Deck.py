# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Deck.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/01/27 12:36:38 by hguesne         #+#    #+#               #
#  Updated: 2026/02/03 13:26:16 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from ex0.Card import Card, Rarity
from ex0.CreatureCard import CreatureCard as CrCa
from ex1.ArtifactCard import ArtifactCard as ArCa
from ex1.SpellCard import SpellCard as SpCa
import random


class Data:
    """Store a collection of predefined cards for deck building."""
    def __init__(self) -> None:
        self.card = {'Creature': [CrCa('Fire Dragon', 5,
                                       Rarity.LEGENDARY.value, 7, 5),
                     CrCa('Goblin Warrior', 3, Rarity.COMMON.value, 2, 5),
                     CrCa('Turtle', 5, Rarity.RARE.value, 0, 15),
                     CrCa('Ice Wizard', 4, Rarity.RARE.value, 3, 4),
                     CrCa("Lightning Elemental", 3,
                          Rarity.UNCOMMON.value, 4, 2),
                     CrCa("Stone Golem", 6, Rarity.RARE.value, 5, 8),
                     CrCa("Shadow Assassin", 3, Rarity.UNCOMMON.value, 5, 2),
                     CrCa("Healing Angel", 4, Rarity.RARE.value, 2, 6),
                     CrCa("Forest Sprite", 1, Rarity.COMMON.value, 1, 1)],

                     'Spell': [SpCa("Lightning Bolt", 3,
                                    Rarity.COMMON.value, "damage"),
                               SpCa("Healing Potion", 2,
                                    Rarity.COMMON.value, "heal"),
                               SpCa("Fireball", 4,
                                    Rarity.UNCOMMON.value, "damage"),
                               SpCa("Shield Spell", 1,
                                    Rarity.COMMON.value, "buff"),
                               SpCa("Meteor", 8,
                                    Rarity.LEGENDARY.value, "damage"),
                               SpCa("Ice Shard", 2,
                                    Rarity.COMMON.value, "damage"),
                               SpCa("Divine Light", 5,
                                    Rarity.RARE.value, "heal"),
                               SpCa("Magic Missile", 1,
                                    Rarity.COMMON.value, "damage")],

                     'Artifact': [ArCa("Mana Crystal", 2,
                                       Rarity.COMMON.value, 5,
                                       "+1 mana per turn"),
                                  ArCa("Sword of Power", 3,
                                  Rarity.UNCOMMON.value, 3,
                                  "+2 attack to equipped creature"),
                                  ArCa("Ring of Wisdom", 4,
                                  Rarity.RARE.value, 4,
                                  "Draw an extra card each turn"),
                                  ArCa("Shield of Defense", 5,
                                  Rarity.RARE.value, 6,
                                  "+3 health to all friendly creatures"),
                                  ArCa("Crown of Kings", 7,
                                  Rarity.LEGENDARY.value, 8,
                                  "+1 cost reduction to all cards"),
                                  ArCa("Boots of Speed", 2,
                                  Rarity.UNCOMMON.value, 2,
                                  "Cards cost 1 less mana"),
                                  ArCa("Cloak of Shadows", 3,
                                  Rarity.UNCOMMON.value, 3,
                                  "Creatures have stealth"),
                                  ArCa("Staff of Elements", 6,
                                  Rarity.LEGENDARY.value, 7,
                                  "+1 spell damage")]}


class Deck:
    """Represent a deck of cards for a player."""
    def __init__(self, name: str) -> None:
        """Initialize a deck with a name.

        Args:
            name (str): The name of the deck owner.
        """
        self.name = name
        self.deck = []

    def add_card(self, card: Card) -> None:
        """Add a card to the deck.

        Args:
            card (Card): The card to add to the deck.
        """
        self.deck.append(card)

    def remove_card(self, card_name: str) -> bool:
        """Remove a card from the deck by name.

        Args:
            card_name (str): The name of the card to remove.

        Returns:
            bool: True if the card was removed, False otherwise.
        """
        try:
            for card in self.deck:
                if card.name == card_name:
                    self.deck.remove(card)
                    return True
            return False

        except ValueError:
            print(f"Card: {card_name} not in a deck")
            return False

    def shuffle(self) -> None:
        """Shuffle the cards in the deck randomly."""
        random.shuffle(self.deck)

    def draw_card(self) -> Card:
        """Draw the top card from the deck.

        Returns:
            Card: The card drawn from the deck.
        """
        card_draw = self.deck[0]
        self.remove_card(card_draw.name)
        return card_draw

    def get_deck_stats(self) -> dict:
        """Get statistics about the deck composition.

        Returns:
            dict: Dictionary with total cards, creatures, spells,
            artifacts and average cost.
        """
        total = 0
        creatures = 0
        artifacts = 0
        spells = 0

        for card in self.deck:
            total += card.cost
            if isinstance(card, CrCa):
                creatures += 1
            elif isinstance(card, ArCa):
                artifacts += 1
            elif isinstance(card, SpCa):
                spells += 1

        return {'total_card': len(self.deck),
                'creatures': creatures,
                'spells': spells,
                'artifacts': artifacts,
                'avg_cost': round(total/len(self.deck), 1)}
