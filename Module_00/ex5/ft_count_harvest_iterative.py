#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_count_harvest_iterative.py                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 02:16:38 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 02:16:42 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_count_harvest_iterative() -> None:
    """Display a countdown until harvest using an iterative approach.
    """
    i = 0
    harvest = int(input("Days until harvest: "))
    tab = range(1, harvest + 1)

    while i < harvest:
        print(f"Day {tab[i]}")
        i += 1
    print("Harvest time!")


def main() -> None:
    ft_count_harvest_iterative()


# if __name__ == "__main__":
#     main()
