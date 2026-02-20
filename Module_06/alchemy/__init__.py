# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  __init__.py                                       :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 14:27:53 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:27:55 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from .elements import create_fire, create_water

VERSION = "1.0.0"
__author__ = "Master Pythonicus"
__all__ = ["create_fire", "create_water"]
