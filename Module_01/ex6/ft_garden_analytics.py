#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_analytics.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 03:52:59 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 03:56:56 by hguesne         ###   ########.fr        #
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


@staticmethod
def bloom(age: int, height: int) -> str:
    """Determines the flower's blooming status.

    Args:
        age (int): Flower's age in days
        height (int): Flower's height in cm

    Returns:
        str: Blooming status message
    """
    if age > 20 and height > 20:
        return "blooming"
    else:
        return "not blooming."


class FloweringPlant(Plant):
    """Represents a plant that produces flowers.

    Args:
        Plant (Plant): Parent class for FloweringPlant
    """
    count = 0

    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        """Initializes a new FloweringPlant instance.

        Args:
            name (str): Plant's name
            height (int): Plant's height in cm
            age (int): Plant's age in days
            color (str): Flower's color
        """
        super().__init__(name=name, height=height, age=age)
        self.color = color
        self.isbloom = bloom(self._age, self.height)
        FloweringPlant.count += 1


class PrizeFlower(FloweringPlant):
    """Represents a prize-winning flower.

    Args:
        FloweringPlant (Plant): Parent class for PrizeFlower
    """
    count = 0
    count_prize_point = 0

    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        """Initializes a new PrizeFlower instance.

        Args:
            name (str): Prize flower's name
            height (int): Prize flower's height in cm
            age (int): Prize flower's age in days
            color (str): Prize flower's color
        """
        super().__init__(name=name, height=height, age=age, color=color)
        self.isbloom = bloom(self._age, self.height)
        self.prizepoint = 10
        PrizeFlower.count_prize_point += 10
        PrizeFlower.count += 1


class GardenManager:
    """
    Manages a garden and its plants.
    """
    count = 0

    def __init__(self, name: str) -> None:
        """Creates a new garden manager.

        Args:
            name (str): Gardener's name
        """
        self.gardener_name = name
        self.data = []
        GardenManager.count += 1
        print(f"Garden manager \"{self.gardener_name}\" was created")

    def add_plant(self, plant: Plant) -> None:
        """Adds a plant to the garden.

        Args:
            plant (Plant): Plant instance or subclass to add
        """
        self.data.append(plant)
        print(f"Added {plant.name} to {self.gardener_name}'s garden")

    def grow_all(self) -> None:
        """
        Grows all plants in the garden.
        """
        print(f"{self.gardener_name} is helping all plants grow...")
        for p in self.data:
            p.grow()
            print(f"{p.name} grew 2 cm")

    def height_valid(self) -> bool:
        """Checks if all plant heights are valid.

        Returns:
            bool: False if any height is negative, otherwise True
        """
        for i in self.data:
            if i.height < 0:
                return False
        return True

    def report(self) -> None:
        """
        Displays all garden information and statistics.
        """

        print(f"=== {self.gardener_name}'s Garden Report ===")
        print("Plants in garden:")

        for p in self.data:
            if isinstance(p, PrizeFlower):
                print(f"- {p.name}: {p.height}cm, {p.color} " +
                      f"flowers ({p.isbloom}), Prize points: {p.prizepoint}")
            elif isinstance(p, FloweringPlant):
                print(f"- {p.name}: {p.height}cm, {p.color} " +
                      f"flowers ({p.isbloom})")
            else:
                print(f"- {p.name}: {p.height}cm")

        print(f"\nPlant added: {Plant.count}, " +
              f"Total growth: {Plant.growth_count}cm")

        print(f"Plant types: {GardenStats.count_regular()} regular, " +
              f"{GardenStats.count_flowering_plant()} flowering, " +
              f"{GardenStats.count_prize_flower()} prize flower\n")

        print(f"Height validation test: {self.height_valid()}")

    @classmethod
    def create_garden_network(cls, gardeners_init: list) -> list:
        """Creates a network of garden managers.

        Args:
            gardeners_init (list): List of gardener names

        Returns:
            list: List of GardenManager instances
        """
        return [cls(gardener_name) for gardener_name in gardeners_init]


class GardenStats(GardenManager):
    """A helper class for calculating garden statistics.

    Args:
        GardenManager (GardenManager): Parent class providing garden management
    """
    def __init__(self) -> None:
        """
        Initializes the GardenStats instance.
        """
        super().__init__()

    @staticmethod
    def count_total() -> int:
        """Returns the total number of plants.

        Returns:
            int: Total number of Plant instances
        """
        return Plant.count

    @staticmethod
    def count_regular() -> int:
        """Returns the number of regular plants.

        Returns:
            int: Number of regular (non-flowering) plants
        """
        return Plant.count - FloweringPlant.count

    @staticmethod
    def count_flowering_plant() -> int:
        """Returns the number of flowering plants.

        Returns:
            int: Number of flowering plants excluding prize flowers
        """
        return FloweringPlant.count - PrizeFlower.count

    @staticmethod
    def count_prize_flower() -> int:
        """Returns the number of prize flowers.

        Returns:
            int: Total number of prize flowers
        """
        return PrizeFlower.count

    @staticmethod
    def count_garden_manager() -> int:
        """Returns the number of garden managers.

        Returns:
            int: Total number of garden managers
        """
        return GardenManager.count

    @classmethod
    def score(cls, data: list) -> int:
        """Calculates the total score based on plant heights.

        Args:
            data (list): List of plants in the garden

        Returns:
            int: Sum of all plant heights
        """
        result = 0
        for i in data:
            result += i.height
        return result


def main() -> None:
    print("=== Garden Management System Demo ===\n")
    alice, bob = GardenManager.create_garden_network(["Alice", "Bob"])
    plant1 = Plant("Oak Tree", 125, 25)
    plant2 = FloweringPlant("Rose", 28, 68, "red")
    plant3 = PrizeFlower("Lilium", 61, 184, "white")
    print()
    alice.add_plant(plant1)
    alice.add_plant(plant2)
    alice.add_plant(plant3)
    print()
    alice.grow_all()
    print()
    alice.report()
    print(f"Garden scores - {alice.gardener_name}: " +
          f"{GardenStats.score(alice.data)}, {bob.gardener_name}: " +
          f"{GardenStats.score(bob.data)}")
    print(f"Total gardens managed: {GardenManager.count}")


if __name__ == "__main__":
    main()
