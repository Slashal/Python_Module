#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_import_transmutation.py                        :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 12:11:18 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 12:11:30 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import alchemy.elements
import alchemy.potions
from alchemy.elements import create_water
from alchemy.potions import healing_potion as heal
from alchemy.potions import wisdom_potion as wisdom
from alchemy.elements import create_earth, create_fire
from alchemy.potions import strength_potion


def main() -> None:
    """Execute import transmutation mastery demonstrations.
    Tests multiple import methods: full module imports, specific function
    imports, aliased imports, and multiple imports in one statement.
    """

    print("\n=== Import Transmutation Mastery ===\n")

    print("Method 1 - Full module import:")
    print("alchemy.elements.create_fire():", alchemy.elements.create_fire())
    print("alchemy.potions.invisibility_potion():",
          alchemy.potions.invisibility_potion())

    print("\nMethod 2 - Specific function import:")
    print("create_water():", create_water())

    print("\nMethod 3 - Aliased import:")
    print("heal():", heal())
    print("wisdom():", wisdom())

    print("\nMethod 4 - Multiple imports:")
    print("create_earth():", create_earth())
    print("create_fire():", create_fire())
    print("strength_potion():", strength_potion())

    print("\nAll import transmutation methods mastered!")


if __name__ == '__main__':
    main()
