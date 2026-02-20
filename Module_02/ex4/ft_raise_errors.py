#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_raise_errors.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:12:03 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:14:38 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def check_plant_health(plant_name: str, water_level: int,
                       sunlight_hours: int) -> None:
    """Check different plant values (name, water level, sunlight hour)

    Args:
        plant_name (str): plant's name
        water_level (int): plant water's level
        sunlight_hours (int): plant sunlight's hour

    Raises:
        ValueError: Raise an error when :
            - plant name is incorrect
            - water level is too high or too low
            - sunlight hour is too high or too low
    """
    try:
        if plant_name is None or plant_name == "":
            raise ValueError("Error: Plant name cannot be empty!")
        if water_level < 1:
            raise ValueError(f"Error: Water level {water_level} " +
                             "is too low (min 1)")
        if water_level > 10:
            raise ValueError(f"Error: Water level {water_level} " +
                             "is too high (max 10)")
        if sunlight_hours < 2:
            raise ValueError(f"Error: Sunlight hours {sunlight_hours} " +
                             "is too low (min 2)")
        if sunlight_hours > 12:
            raise ValueError(f"Error: Sunlight hours {sunlight_hours} " +
                             "is too high (max 12)")
        print(f"Plant '{plant_name}' is healthy!")

    except ValueError as e:
        print(e)


def test_plant_checks() -> None:
    """Perform different test_plant_check(), with correct and incorrect values
    """
    print("=== Garden Plant Health Checker ===")
    print("\nTesting good values...")
    check_plant_health("tomato", 5, 5)

    print("\nTesting empty plant name...")
    check_plant_health("", 5, 5)

    print("\nTesting bad water level...")
    check_plant_health("tomato", 15, 5)

    print("\nTesting bad sunlight hours...")
    check_plant_health("tomato", 5, 0)

    print("\nAll error raising tests completed!")


def main() -> None:
    test_plant_checks()


# if __name__ == "__main__":
#     main()
