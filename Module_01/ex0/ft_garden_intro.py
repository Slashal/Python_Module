#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_intro.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 03:15:35 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 03:15:46 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_garden_intro() -> None:
    """
    Displays basic information about a garden plant.
    """
    name = "Rhododendron"
    height = 128
    age = 320

    print(f"Plant = {name}")
    print(f"Height = {height} cm")
    print(f"Age = {age} days")


def main() -> None:
    print("=== Welcome to My Garden ===\n")
    ft_garden_intro()
    print("\n=== End of Program ===")


if __name__ == "__main__":
    main()
