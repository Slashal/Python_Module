#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_management.py                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:15:43 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:25:32 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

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


class SunlightError(GardenError):
    """Sunlight Error type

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


class Plant:
    """
    Represents a plant with a name, water level, and sunlight hour.
    """
    def __init__(self, name: str, water: int, sun: int) -> None:
        """
        Initializes a new Plant instance.

        Args:
            name (str): Plant's name
            water (int): Plant water's level
            sun (int): Plant sunlight's exposition in hour
        """
        self.name = name
        self.water = water
        self.sun = sun


class GardenManager:
    """Garden manager class
    """
    def __init__(self, tank: int) -> None:
        """Initializes a new GardenManager instance.

        Args:
            tank (int): Water level in tank
        """
        self.data = []
        self.tank = tank

    def add_plant(self, plant: Plant) -> None:
        """Add plant to self.data list

        Args:
            plant (Plant): plant to add in GardenManager class

        Raises:
            PlantError: Raise an error when plant.name is empty
        """
        try:
            if plant.name is None or plant.name == "":
                raise PlantError("Error adding plant: Plant name cannot " +
                                 "be empty!")
            self.data.append(plant)
            print(f"Added {plant.name} successfully")

        except PlantError as e:
            print(f"{e}")

    def water_plants(self) -> None:
        """Watering all plant with valid name
        """
        print("Opening watering system")

        try:
            for plant in self.data:
                plant.name + "42"
                print(f"Watering {plant.name} - sucess")
        except Exception:
            print(f"Error: Cannot water {plant.name} - invalid plant!")
        finally:
            print("Closing watering system (cleanup)\n")

    def check_plant_health(self) -> None:
        """Check different plant's value and raise an error if
        one is incorrect

        Raises:
            WaterError: Raise an error if plant water's level is too high,
            too low, or if tank water's level is too low
            SunlightError: Raise an error if plant sunlight's hours
            is too high, or too low
        """
        for plant in self.data:
            try:
                if plant.water < 1:
                    raise WaterError(f"Error checking {plant.name}: " +
                                     f"Water level {plant.water} " +
                                     "is too low (min 1)")
                if plant.water > 10:
                    raise WaterError(f"Error checking {plant.name}: " +
                                     f"Water level {plant.water} " +
                                     "is too high (max 10)")
                if plant.sun < 2:
                    raise SunlightError(f"Error checking {plant.name}: " +
                                        f"Sunlight hours {plant.sun} " +
                                        "is too low (min 2)")
                if plant.sun > 12:
                    raise SunlightError(f"Error checking {plant.name}: " +
                                        f"Sunlight hours {plant.sun} " +
                                        "is too high (max 12)")
                print(f"{plant.name}: healthy (water: {plant.water}, " +
                      f"sun: {plant.sun})")

            except (WaterError, SunlightError) as e:
                print(e)

        print("\nTesting error recovery...")
        try:
            if self.tank < 100:
                raise WaterError("Caught GardenError: " +
                                 "Not enough water in tank!")
            else:
                print("No water error")
        except WaterError as e:
            print(f"{e}")
        finally:
            print("System recovered and continuing...\n")


def main() -> None:
    print("=== Garden Management System ===\n")
    garden = GardenManager(10)
    tomato = Plant("tomato", 5, 8)
    lettuce = Plant("lettuce", 15, 8)
    empty = Plant("", 5, 5)

    print("Adding plants to garden...")
    garden.add_plant(tomato)
    garden.add_plant(lettuce)
    garden.add_plant(empty)

    print("\nWatering plants...")
    garden.water_plants()

    print("\nChecking plant health...")
    garden.check_plant_health()

    print("Garden management system test complete!")


# if __name__ == "__main__":
#     main()
