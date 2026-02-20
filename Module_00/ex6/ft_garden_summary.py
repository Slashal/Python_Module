#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_summary.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 02:16:55 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 02:16:59 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_garden_summary() -> None:
    """Display a summary of garden information.
    """
    garden_name = input("Enter garden name: ")
    number_plant = input("Enter number of plants: ")

    print(f"Garden: {garden_name}")
    print(f"Plants: {number_plant}")
    print("Status: Growing well!")


def main() -> None:
    ft_garden_summary()


# if __name__ == "__main__":
#     main()
