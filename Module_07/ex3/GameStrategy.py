# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  GameStrategy.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 10:47:44 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:41:19 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from abc import ABC, abstractmethod


class GameStrategy(ABC):
    """Abstract interface for game turn execution strategies."""
    @abstractmethod
    def execute_turn(self, hand: list, battlefield: list) -> dict:
        pass

    @abstractmethod
    def get_strategy_name(self) -> str:
        pass

    @abstractmethod
    def prioritize_targets(self, available_targets: list) -> list:
        pass
