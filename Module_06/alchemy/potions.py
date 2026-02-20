# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  potions.py                                        :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 14:19:06 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:21:18 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from .elements import create_fire, create_water, create_air, create_earth


def healing_potion() -> str:
    """Brew a healing potion.

    Returns:
        str: A description of the brewed healing potion.
    """
    return f"Healing potion brewed with {create_fire()} and {create_water()}"


def strength_potion() -> str:
    """Brew a strength potion.

    Returns:
        str: A description of the brewed strength potion.
    """
    return f"Strength potion brewed with {create_earth()} and {create_fire()}"


def invisibility_potion() -> str:
    """Brew an invisibility potion.

    Returns:
        str: A description of the brewed invisibility potion.
    """
    return "Invisibility potion brewed with " +\
           f"{create_air()} and {create_water()}"


def wisdom_potion() -> str:
    """Brew a wisdom potion.

    Returns:
        str: A description of the brewed wisdom potion.
    """
    return f"Wisdom potion brewed with all elements: {create_water()}," +\
           f" {create_air()}, {create_earth()}, {create_fire()}"
