#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  construct.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/03 12:39:45 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:01:38 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import os
import sys
import site


def main() -> None:
    if sys.prefix == sys.base_prefix:

        print("MATRIX STATUS:  You're still plugged in\n")
        print("Python executable: ", sys.executable)
        print("Virtual Environment: None detected\n")

        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")

        print("To enter the construct, run:")
        print("python3 -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix\n")

        print("matrix_env")
        print("Scripts")
        print("activate # On Windows")

        print("\nThen run this program again.")
    else:
        print("MATRIX STATUS: Welcome to the construct\n")
        print("Python executable:", sys.executable)
        print("Virtual Environment:", os.path.basename(sys.prefix))
        print("Environment Path:", sys.prefix)

        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system")

        print("Package installation path:")
        print(site.USER_SITE)


if __name__ == '__main__':
    main()
