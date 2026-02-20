#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_data.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 03:16:08 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 03:16:11 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Plant:
    """
    Represents a plant with a name, a height, and an age.
    """
    def __init__(self, name: str, height: int, age: int) -> None:
        """
        Initializes a new Plant instance and display it.

        Args:
            name (str): Plant's name
            height (int): Plant's height in cm
            age (int): Plant's age in days
        """
        self.name = name
        self.height = height
        self.age = age
        print(f"{self.name.capitalize()}: "
              f"{self.height} cm, {self.age} days old")


def main() -> None:
    print("=== Garden Plant Registry ===\n")
    Plant(name="bamboo", height=123, age=369)
    Plant(name="abelia", height=34, age=65)
    Plant(name="cactus", height=10, age=34)


if __name__ == "__main__":
    main()
