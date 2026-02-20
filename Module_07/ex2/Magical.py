# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Magical.py                                        :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 10:43:04 by hguesne         #+#    #+#               #
#  Updated: 2026/02/03 10:43:06 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from abc import ABC, abstractmethod


class Magical(ABC):
    """Interface for cards with magical abilities."""

    @abstractmethod
    def cast_spell(self, spell_name: str, targets: list) -> dict:
        pass

    @abstractmethod
    def channel_mana(self, amount: int) -> dict:
        pass

    @abstractmethod
    def get_magic_stats(self) -> dict:
        pass
