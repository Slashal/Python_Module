#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_count_harvest_recursive.py                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 02:16:46 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 02:16:50 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_count_harvest_recursive() -> None:
    """Display a countdown until harvest using a recursive approach.
    """
    def ft_print_harvest(harvest: int, tab: list) -> None:
        """Recursively print harvest countdown days.

        Args:
            harvest (int): Number of days until harvest
            tab (list): List containing countdown sequence
        """
        if harvest != 0:
            ft_print_harvest(harvest - 1, tab)
        print(f"Day {tab[harvest]}")

    harvest = int(input("Days until harvest: "))
    tab = range(1, harvest + 1)
    ft_print_harvest(harvest - 1, tab)
    print("Harvest time!")


def main() -> None:
    ft_count_harvest_recursive()


# if __name__ == "__main__":
#     main()
