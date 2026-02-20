#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_different_errors.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:02:51 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:03:59 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def garden_operations(test: str, file: str, key: str) -> None:
    """Function that cause an error

    Args:
        test (str): test to be performed (value, division, file, key, all)
        file (str): file name who doesn't exist
        key (str): dictionnary key who doesn't exist
    """
    if test == "value":
        print("Testing ValueError...")
        int("abc")
    elif test == "division":
        print("Testing ZeroDivisionError...")
        10/0
    elif test == "file":
        print("Testing FileNotFoundError...")
        open(file)
    elif test == "key":
        print("Testing KeyError...")
        dic = {}
        print(dic[key])
    elif test == "all":
        print("Testing multiple errors together...")
        int("abc")
        10/0
        open(file)
        dic = {}
        print(dic[key])
    else:
        print("Please verify your args")


def test_error_types() -> None:
    """Do all garden_operation() test, but with Error types
    """
    file = "missing.txt"
    key = "missing_plant"

    try:
        garden_operations("value", file, key)
    except ValueError as e:
        print(f"Caught ValueError: {e}\n")
    try:
        garden_operations("division", file, key)
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}\n")
    try:
        garden_operations("file", file, key)
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: {e}\n")
    try:
        garden_operations("key", file, key)
    except KeyError as e:
        print(f"Caught KeyError: {e}\n")
    try:
        garden_operations("all", file, key)
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues! \n")
    print("All error types tested successfully!")


def main() -> None:
    # garden_operations("value", "missing.txt", "missing\\_plant")
    test_error_types()


if __name__ == "__main__":
    main()
