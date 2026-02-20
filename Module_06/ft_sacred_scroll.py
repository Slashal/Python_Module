#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_sacred_scroll.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 11:59:24 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 11:59:56 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import alchemy.elements


def main() -> None:
    """Execute sacred scroll mastery demonstrations.

    Tests direct module access and package-level access controlled by
    __init__.py, demonstrating namespace management and metadata access.
    """

    print("=== Sacred Scroll Mastery ===\n")

    print("Testing direct module access:")
    print("alchemy.elements.create_fire():", alchemy.elements.create_fire())
    print("alchemy.elements.create_water():", alchemy.elements.create_water())
    print("alchemy.elements.create_earth():", alchemy.elements.create_earth())
    print("alchemy.elements.create_air():", alchemy.elements.create_air())

    print("\nTesting package-level access (controlled by __init__.py):")
    print("alchemy.create_fire():", alchemy.create_fire())
    print("alchemy.create_water():", alchemy.create_water())

    try:
        print("alchemy.create_earth():", alchemy.create_earth())
    except AttributeError:
        print("alchemy.create_earth(): AttributeError - not exposed")

    try:
        print("alchemy.create_air():", alchemy.create_air())
    except AttributeError:
        print("alchemy.create_air(): AttributeError - not exposed")

    print("\nPackage metadata:")
    print("Version:", alchemy.VERSION)
    print("Author:", alchemy.__author__)


if __name__ == '__main__':
    main()
