# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  validator.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 14:30:33 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:30:36 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def validate_ingredients(ingredients: str) -> str:
    """Validate a list of ingredients.

    Checks if all provided ingredients are recognized magical elements.
    Recognized ingredients are: fire, air, earth, water.

    Args:
        ingredients (str): Space-separated ingredient names to validate.

    Returns:
        str: A message indicating whether ingredients are valid or invalid.
    """
    lst = ingredients.split(" ")

    for ingredient in lst:
        if ingredient != 'fire' and ingredient != 'air'\
                and ingredient != 'earth' and ingredient != 'water':
            return f"{ingredients} - INVALID"
    return f"{ingredients} - VALID"
