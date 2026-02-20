#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_command_quest.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:30:22 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:30:29 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import sys


def main() -> None:
    """Display command line arguments and their count.

    Processes and displays the program name and all command line arguments
    provided by the user. Shows the total count of arguments received.
    """
    # Calculate the number of arg
    print("=== Command Quest ===")
    lenght = len(sys.argv)

    # Display only the program name if the program name is the only arg given
    if lenght == 1:
        print("No arguments provided!")
        print(f"Program name: {sys.argv[0]}")
        print(f"Total arguments: {lenght}")

    # Display program's name and each arg individually
    else:
        print(f"Program name: {sys.argv[0]}")
        print(f"Arguments received: {lenght - 1}")
        i = 1

        while i < lenght:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1

        print(f"Total arguments: {lenght}")


if __name__ == '__main__':
    main()
