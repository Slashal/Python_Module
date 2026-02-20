#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_ancient_text.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 11:12:17 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 11:19:42 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def main() -> None:

    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print("Accessing Storage Vault: ancient_fragment.txt")

    # Try-except block to handle FileNotFoundError
    try:

        # Open the text file
        vault = open('ancient_fragment.txt', 'r')

        # Display success message
        print("Connection established...\n")

        # Store file content in variable
        content = vault.read()

        # Display recovered data
        print("RECOVERED DATA:")
        print(content)

        # Close the file
        vault.close()

        # Display completion message
        print("\nData recovery complete. Storage unit disconnected.")

    except FileNotFoundError:
        print("Error: File not found, place the file " +
              "\"ancient_fragment.txt\" in the same folder " +
              "than ft_ancient_text.py")


if __name__ == "__main__":
    main()
