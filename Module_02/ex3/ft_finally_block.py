#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_finally_block.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:08:48 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:11:12 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def water_plants(plant_list: list) -> None:
    """Watering all plant in plant_list

    Args:
        plant_list (list): all plants that need to be watered
    """
    print("=== Garden Watering System ===\n")
    print("Testing normal watering...")
    print("Opening watering system")

    try:
        for plant in plant_list:
            plant + "42"
            print(f"Watering {plant}")
    except TypeError:
        print(f"Error: Cannot water {plant} - invalid plant!")
    finally:
        print("Closing watering system (cleanup)\n")
        print("Cleanup always happens, even with errors!")


def test_watering_system() -> None:
    """Perform water_plants() test with valid plant_list and
    unvailable plant_list
    """
    plant = ["tomato", "lettuce", "carrots"]
    plant2 = ["tomato", None, "carrots"]
    water_plants(plant)
    print("Watering completed successfully!\n")
    water_plants(plant2)


def main() -> None:
    test_watering_system()


# if __name__ == "__main__":
#     main()
