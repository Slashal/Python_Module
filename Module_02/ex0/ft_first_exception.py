#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_first_exception.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 03:59:45 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:02:03 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def check_temperature(temp_str: str) -> bool:
    """Check temperature and return 1 if temp_str is a valid number

    Args:
        temp_str (str): temperature

    Returns:
        bool: 1 if temp_str is valid, otherwise : 0
    """
    print(f"Testing temperature: {temp_str}")
    try:
        temp = int(temp_str)

        if temp < 0:
            print(f"Error: {temp}°C is too cold for plants (min 0°C)\n")
        elif temp >= 0 and temp <= 40:
            print(f"Temperature {temp}°C is perfect for plants!\n")
        else:
            print(f"Error: {temp}°C is too hot for plants (max 40°C)\n")
        return 1

    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number\n")
        return 0


def test_temperature_input() -> None:
    """Test each case ask in subject
    """
    print("=== Garden Temperature Checker ===\n")
    check_temperature("25")
    check_temperature("abc")
    check_temperature("100")
    check_temperature("-50")
    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature_input()


# if __name__ == "__main__":
#     main()
