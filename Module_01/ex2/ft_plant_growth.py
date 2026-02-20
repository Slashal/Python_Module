#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_growth.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 03:16:53 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 03:19:55 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Plant:
    """
    Represents a plant with a name, height, and age.
    """
    def __init__(self, name: str, height: int, age: int) -> None:
        """
        Initializes a new Plant instance.

        Args:
            name (str): Plant's name
            height (int): Plant's height in cm
            age (int): Plant's age in days
        """
        self.name = name
        self.height = height
        self._age = age

    def grow(self) -> None:
        """
        Increases the plant's height by 2 cm.
        """
        self.height += 2

    def age(self) -> None:
        """
        Increases the plant's age by 1 day.
        """
        self._age += 1

    def get_info(self) -> None:
        """
        Displays information about the plant.
        """
        print(f"{self.name}: {self.height} cm, {self._age} days old")


def main() -> None:
    i = 1
    period = 7
    plant1 = Plant(name="Abelia", height=34, age=65)
    temp = plant1.height

    print("=== Day 1 ===")
    plant1.get_info()

    while i < period:
        plant1.grow()
        plant1.age()
        i += 1

    print(f"\n=== Day {i} ===")
    plant1.get_info()
    temp = plant1.height - temp
    print(f"\nGrowth during this period: +{temp} cm")


if __name__ == "__main__":
    main()
