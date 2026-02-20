# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  spellbook.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 14:30:19 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 14:30:22 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def record_spell(spell_name: str, ingredients: str) -> str:
    """Record a spell with validated ingredients.

    Validates the provided ingredients using a late import to avoid
    circular dependencies, then records the spell if valid.

    Args:
        spell_name (str): The name of the spell to record.
        ingredients (str): Space-separated ingredient names to validate.

    Returns:
        str: A message indicating whether the spell was recorded successfully.
    """
    # Do a late import to avoid circular dependency
    from .validator import validate_ingredients
    valid = validate_ingredients(ingredients)

    if "INVALID" in valid:
        return f"Spell rejected: {spell_name} ({ingredients} - INVALID)"

    else:
        return f"Spell recorded: {spell_name} ({ingredients} - VALID)"
