# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  basic.py                                          :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 14:28:14 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:28:23 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from alchemy.elements import create_fire, create_earth


def lead_to_gold() -> str:
    """Transmute lead into gold.

    Returns:
        str: A description of the transmutation process.
    """
    return f"Lead transmuted to gold using {create_fire()}"


def stone_to_gem() -> str:
    """Transmute stone into a gem.

    Returns:
        str: A description of the transmutation process.
    """
    return f"Stone transmuted to gem using {create_earth()}"
