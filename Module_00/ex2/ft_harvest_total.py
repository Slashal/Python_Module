#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_harvest_total.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 02:16:13 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 02:16:16 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_harvest_total() -> None:
    """Calculate and display the total harvest from three days.
    """
    day1 = int(input("Day 1 harvest: "))
    day2 = int(input("Day 2 harvest: "))
    day3 = int(input("Day 3 harvest: "))
    total = day1+day2+day3
    print(f"Total harvest: {total}")


def main() -> None:
    ft_harvest_total()


# if __name__ == "__main__":
#     main()
