#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_custom_errors.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:05:09 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:07:38 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Plant:
    """
    Represents a plant with a name, a height, and an age.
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
        self.age = age


class GardenError(Exception):
    """Garden error type

    Args:
        Exception (class): All Error type
    """
    pass


class PlantError(GardenError):
    """Plant Error type

    Args:
        GardenError (Exception): Garden Error type
    """
    pass


class WaterError(GardenError):
    """Water Error type

    Args:
        GardenError (Exception): Garden Error type
    """
    pass


def ft_custom_error(test: str) -> None:
    """Use custom errors in different situations

    Args:
        test (str): test to be performed (plant, water, all)

    Raises:
        PlantError: An error type related to plant
        WaterError: An error type related to water
    """
    plant1 = Plant(name="Tomato", height=123, age=101)
    tank = 85

    if test == "plant":
        print("Testing PlantError...")
        try:
            if plant1.age > 100:
                raise PlantError("test")
            else:
                print("No plant error")
        except PlantError:
            print("Caught PlantError: The tomato plant is wilting!\n")

    elif test == "water":
        print("Testing WaterError...")
        try:
            if tank < 100:
                raise WaterError
            else:
                print("No water error")
        except WaterError:
            print("Caught WaterError: Not enough water in the tank!\n")

    elif test == "all":
        print("Testing catching all garden errors...")
        try:
            if plant1.age > 100:
                raise PlantError
            else:
                print("No plant error")
        except PlantError:
            print("Caught a garden error: The tomato plant is wilting!")
        try:
            if tank < 100:
                raise WaterError
            else:
                print("No water error")
        except WaterError:
            print("Caught a garden error: Not enough water in the tank!\n")


def ft_test_custom_errors() -> None:
    """perform all test
    """
    print("=== Custom Garden Errors Demo ===\n")
    ft_custom_error("plant")
    ft_custom_error("water")
    ft_custom_error("all")


def main() -> None:
    ft_test_custom_errors()


# if __name__ == "__main__":
#     main()
