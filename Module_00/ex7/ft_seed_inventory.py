#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_seed_inventory.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 02:17:04 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 02:17:07 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    """Track seed inventory with precise data types.

    Args:
        seed_type (str): Type of seed
        quantity (int): Quantity of seeds
        unit (str): Unit of measurement (packets, grams, or area)
    """
    if unit == "packets":
        print(f"{seed_type} seeds: {quantity} {unit} available".capitalize())
    elif unit == "grams":
        print(f"{seed_type} seeds: {quantity} {unit} total".capitalize())
    elif unit == "area":
        print(f"{seed_type} seeds: cover {quantity} \
square meters".capitalize())
    else:
        print("Unknown unit type")


def main() -> None:
    ft_seed_inventory("tomato", 15, "packets")


if __name__ == "__main__":
    main()
