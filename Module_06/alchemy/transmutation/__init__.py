# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  __init__.py                                       :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 14:29:28 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:29:35 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from .basic import lead_to_gold, stone_to_gem
from .advanced import philosophers_stone, elixir_of_life

VERSION = "1.0.0"
__author__ = "Master Pythonicus"
__all__ = ["lead_to_gold", "stone_to_gem", "philosophers_stone",
           "elixir_of_life"]
