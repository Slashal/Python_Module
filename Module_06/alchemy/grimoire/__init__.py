# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  __init__.py                                       :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 14:30:43 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:30:45 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from .spellbook import record_spell
from .validator import validate_ingredients

VERSION = "1.0.0"
__author__ = "Master Pythonicus"
__all__ = ["record_spell", "validate_ingredients"]
