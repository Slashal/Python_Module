#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_age.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 02:16:21 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 02:16:23 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def ft_plant_age() -> None:
    """Check if a plant is ready to harvest based on its age.
    """
    plant_age = int(input("Enter plant age in days: "))

    if plant_age > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")


def main() -> None:
    ft_plant_age()


# if __name__ == "__main__":
#     main()
