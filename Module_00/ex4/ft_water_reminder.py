#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_water_reminder.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 02:16:30 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 02:16:33 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_water_reminder() -> None:
    """Check if plants need watering based on days since last watering.
    """
    last_watering = int(input("Days since last watering: "))
    if last_watering > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")


def main() -> None:
    ft_water_reminder()


# if __name__ == "__main__":
#     main()
