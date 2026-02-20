# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Rankable.py                                       :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 11:04:35 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:52:04 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from abc import ABC, abstractmethod


class Rankable(ABC):
    """Provide an interface for rank and win/loss management."""

    @abstractmethod
    def calculate_rating(self) -> int:
        """Compute the rating delta to apply after a match."""
        pass

    @abstractmethod
    def update_wins(self, wins: int) -> None:
        """Apply a number of wins to the current record and rating."""
        pass

    @abstractmethod
    def update_losses(self, losses: int) -> None:
        """Apply a number of losses to the current record and rating."""
        pass

    @abstractmethod
    def get_rank_info(self) -> dict:
        """Return ranking metadata such as wins and losses."""
        pass
