#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_security.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 03:22:39 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 03:41:32 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class SecurePlant:
    """
    Secure height and age value
    """
    def __init__(self, name: str) -> None:
        """
        Initializes a new Plant instance and initialize
        age and height values to 0

        Args:
            name (str): Plant's name
        """
        self.name = name
        self.__height = 0
        self.__age = 0
        print(f"Plant created: {self.name.capitalize()}")

    @property
    def height(self) -> None:
        """
        Returns the private height value.

        Returns:
            int: Plant's height in cm
        """
        return self.__height

    @height.setter
    def height(self, height: int) -> None:
        """
        Sets the private height value.

        Args:
            height (int): Plant's height in cm
        """
        if height >= 0:
            self.__height = height
        else:
            print(f"\nInvalid operation attempted: height {height}" +
                  "cm [REJECTED]")
            print("Security: Negative height rejected")

    @property
    def age(self) -> None:
        """
        Returns the private age value.

        Returns:
            int: Plant's age in days
        """
        return self.__age

    @age.setter
    def age(self, age: int) -> None:
        """
        Sets the private age value.

        Args:
            age (int): Plant's age in days
        """
        if age >= 0:
            self.__age = age
        else:
            print(f"Invalid operation attempted: age {age} days old" +
                  " [REJECTED]")
            print("Security: Negative age rejected\n")

    def set_height(self, height: int) -> None:
        """Sets the plant's height.

        Args:
            height (int): Plant's height in cm
        """
        self.height = height

    def set_age(self, age: int) -> None:
        """Sets the plant's age.

        Args:
            age (int): Plant's age in days
        """
        self.age = age

    def get_age(self):
        """Gets the plant's age.

        Returns:
            int: Plant's age in days
        """
        return self.age

    def get_height(self):
        """Gets the plant's height.

        Returns:
            int: Plant's height in cm
        """
        return self.height


def main() -> None:
    print("=== Garden Security System ===\n")
    height = -10
    age = -5
    plant1 = SecurePlant("Bamboo")
    plant1.set_age(age)
    plant1.set_height(height)

    if height >= 0:
        print(f"Height updated: {plant1.height} cm [OK]")
    if age >= 0:
        print(f"Age updated: {plant1.age} days [OK]")

    print(f"\nCurrent plant: {plant1.name} ({plant1.height} cm, {plant1.age}" +
          " days old)")


if __name__ == "__main__":
    main()
