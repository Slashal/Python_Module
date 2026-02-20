#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_crisis_response.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 11:20:10 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 11:20:37 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def main() -> None:

    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

    # Attempt to read lost_archive.txt and handle FileNotFoundError
    print("CRISIS ALERT: Attempting access to 'lost_archive.txt'...")
    try:
        with open('lost_archive.txt', 'r') as file:
            content = file.read()
            print("SUCCESS:", content)
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")

    print("STATUS: Crisis handled, system stable\n")

    # Attempt to read corrupted_archive.txt and handle PermissionError
    print("CRISIS ALERT: Attempting access to 'corrupted_archive.txt'...")
    try:
        with open('corrupted_archive.txt', 'w') as file:
            content = file.read()
            print("SUCCESS:", content)
    except PermissionError:
        print("RESPONSE: Security protocols deny access")

    print("STATUS: Crisis handled, security maintained\n")

    # Attempt standard archive access with generic exception handling
    print("ROUTINE ACCESS: Attempting access to 'standard_archive.txt'...")
    try:
        with open('standard_archive.txt', 'r') as file:
            content = file.read()
            print("SUCCESS:", content)
    except Exception as e:
        print(f"RESPONSE: Unexpected error: {e}")

    print("STATUS: Normal operations resumed\n")

    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == '__main__':
    main()
