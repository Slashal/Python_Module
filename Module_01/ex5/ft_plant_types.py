#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_types.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 03:42:28 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 03:52:24 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Plant:
    """
    Represents a plant with a name, height, and age.
    """
    count = 0
    growth_count = 0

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

    def grow(self) -> None:
        """
        Increases the plant's height by 2 cm.
        """
        self.height += 2
        Plant.growth_count += 2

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


class Flower(Plant):
    """Represents a flower with color and ability to bloom.

    Args:
        Plant (Plant): Parent class for Flower
    """
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        """Initializes a new Flower instance.

        Args:
            name (str): Flower's name
            height (int): Flower's height in cm
            age (int): Flower's age in days
            color (str): Flower's color
        """
        super().__init__(name, height, age)
        self.color = color
        self.isbloom = self.bloom(self._age, self.height)
        print(f"{self.name} ({self.__class__.__name__}): " +
              f"{self.height}cm, {self._age} days old, {self.color} color")
        print(f"{self.name} is {self.isbloom}")

    def bloom(self, age: int, height: int) -> str:
        """Determines the flower's blooming status.

        Args:
            age (int): Flower's age in days
            height (int): Flower's height in cm

        Returns:
            str: Blooming status message
        """
        if age > 20 and height > 20:
            return "blooming beautyfully !"
        else:
            return "not blooming."


class Tree(Plant):
    """Represents a tree with trunk diameter and shade production.

    Args:
        Plant (Plant): Parent class for Tree
    """
    def __init__(self, name: str, height: int, age: int,
                 trunk_diameter: int) -> None:
        """Initializes a new tree instance

        Args:
            name (str): Tree's name
            height (int): Tree's height in cm
            age (int): Tree's age in days
            trunk_diameter (int): Tree's trunk diameter in cm
        """
        super().__init__(name, age, height)
        self.trunk_diameter = trunk_diameter
        self._produce_shade = self.produce_shade(self.trunk_diameter,
                                                 self.height)
        print(f"{self.name} ({self.__class__.__name__}): " +
              f"{self.height}cm, {self._age} days old, " +
              f"{self.trunk_diameter}cm diameter")
        print(f"{self.name} provides {self._produce_shade} " +
              "square meters of shade")

    def produce_shade(self, trunk_diameter: int, height: int) -> int:
        """Calculates the shade area produced by the tree.

        Args:
            trunk_diameter (int): Tree's trunk diameter in cm
            height (int): Tree's height in cm

        Returns:
            int: Shade area in square meters
        """
        shade = (trunk_diameter * height)/1000
        return shade


class Vegetable(Plant):
    """Represents a vegetable with harvest season and nutritional value.
    """
    def __init__(self, name: str, height: int, age: int, harvest_season: str,
                 nutritional_value: str) -> None:
        """Initializes a new Vegetable instance.

        Args:
            name (str): Vegetable's name
            height (int): Vegetable's height in cm
            age (int): Vegetable's age in days
            harvest_season (str): Vegetable's harvest season
            nutritional_value (str): Vegetable's nutritional value
        """
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        print(f"{self.name} ({self.__class__.__name__}): " +
              f"{self.height}cm, {self._age} days old, {self.harvest_season}")
        print(f"{self.name} is rich in {self.nutritional_value}")


def main() -> None:
    print("=== Garden Plant Types ===\n")
    print("=== Flower ===\n")
    Flower("Rose", 35, 30, "red")
    Flower("Allium", 10, 20, "purple")

    print("\n=== Tree ===\n")
    Tree("Oak", 500, 1825, 50)
    Tree("Peepal", 50, 125, 4)

    print("\n=== Vegetable ===\n")
    Vegetable("Tomato", 80, 90, "summer harvest", "vitamin C")
    Vegetable("Carrot", 15, 36, "summer harvest", "vitamin A")


if __name__ == "__main__":
    main()
