# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  advanced.py                                       :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 14:28:37 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:29:15 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from .basic import lead_to_gold
from ..potions import healing_potion


def philosophers_stone() -> str:
    """Create the legendary philosopher's stone.

    Returns:
        str: A description of the creation process.
    """
    return f"Philosopher’s stone created using {lead_to_gold()} " +\
           f"and {healing_potion()}"


def elixir_of_life() -> str:
    """Create the elixir of eternal life.

    Returns:
        str: A description of the elixir and its effects.
    """
    return "Elixir of life: eternal youth achieved!"
