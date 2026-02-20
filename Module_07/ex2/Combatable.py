# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Combatable.py                                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 10:29:23 by hguesne         #+#    #+#               #
#  Updated: 2026/02/03 10:29:25 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from abc import ABC, abstractmethod
from ex0.Card import Card


class Combatable(ABC):
    """Interface for cards with combat abilities."""

    @abstractmethod
    def attack(self, target: Card) -> dict:
        pass

    @abstractmethod
    def defend(self, incoming_damage: int) -> dict:
        pass

    @abstractmethod
    def get_combat_stats(self) -> dict:
        pass
