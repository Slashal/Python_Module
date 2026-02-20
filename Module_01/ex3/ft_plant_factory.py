#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_factory.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 03:20:39 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 03:21:39 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Plant:
    """
    Represents a plant with a name, height, and age.
    """
    count = 0

    def __init__(self, name: str, height: int, age: int) -> None:
        """
        Initializes a new Plant instance and display it.

        Args:
            name (str): Plant's name
            height (int): Plant's height in cm
            agee (int): Plant's age in days
        """
        self.name = name
        self.height = height
        self._age = age
        Plant.count += 1
        print(f"Created: {self.name} ({self.height} cm, {self._age} days)")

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

        Args:
            plant (Plant): Plant's args whith name, age, height
        """
        print(f"{self.name}: {self.height} cm, {self._age} days old")


def main() -> None:
    print("=== Plant Factory Output ===\n")
    Plant(name="Bamboo", height=123, age=369)
    Plant(name="Abelia", height=34, age=65)
    Plant(name="Cactus", height=10, age=34)
    Plant(name="Rose", height=15, age=23)
    Plant(name="Mint", height=7, age=25)
    print("\nTotal plants created:", Plant.count)


if __name__ == "__main__":
    main()
