#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_coordinate_system.py                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:33:10 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:34:32 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import sys
import math


def calculate_unpack(result: list, position2: tuple) -> None:
    """Calculate a distance and unpack a tuple

    Args:
        result (list): player's position, given in args
        position2 (tuple): initial position (0, 0, 0)
    """
    position = (result[0], result[1], result[2])
    print(f"Position created: {position}")

    distance = math.sqrt((position2[0]-position[0])**2 +
                         (position2[1]-position[1])**2 +
                         (position2[2]-position[2])**2)

    float_distance = round(float(distance), 2)

    print(f"Distance between {position2} and {position}: {float_distance}\n")
    print("Unpacking demonstration:")
    x, y, z = position
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={position[0]}, Y={position[1]}, Z={position[2]}")


def main() -> None:
    """Calculate distance from origin in 3D coordinate system.

    Accepts 3D coordinates either as a single comma-separated argument or
    as three separate arguments, then calculates the Euclidean distance from
    the origin (0, 0, 0) and displays the result with coordinate unpacking.
    """
    print("=== Game Coordinate System ===")

    # Variable initialisation
    result = [0, 0, 0]
    position2 = (0, 0, 0)
    j = 0
    checkerror = 0

    # Split arg in list if the position are in "0,2,2" format
    if len(sys.argv) == 2:
        preresult = sys.argv[1].split(",")
        try:
            for i in preresult:
                if j == 3:
                    checkerror = 1
                    break
                result[j] = int(i)
                j += 1

        except ValueError as e:
            print(f"Error parsing coordinates: {e}")
            print(f"Error details - Type: ValueError, Args: {e}")
            checkerror = 1

    # Split args in list if the position are in 0 2 2 format
    elif len(sys.argv) == 4:
        numbers = [1, 2, 3]
        j = 0
        try:
            for i in numbers:
                result[j] = int(sys.argv[i])
                j += 1

        except ValueError as e:
            print(f"Error parsing coordinates: {e}")
            print(f"Error details - Type: ValueError, Args: {e}")
            checkerror = 1

    else:
        checkerror = 1

    # Calculate distance between two position and display it
    if len(result) == 3 and checkerror == 0:
        calculate_unpack(result, position2)
    else:
        print("The number of arguments (int) requested (3) " +
              "has not been reached")


if __name__ == '__main__':
    main()
