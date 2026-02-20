#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_vault_security.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 11:18:04 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 11:19:55 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def main() -> None:

    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")

    # Open both files using context manager (with statement)
    print("Initiating secure vault access...")
    with open('security_protocols.txt', 'r+') as file, \
         open('classified_data.txt', 'r+') as file2:
        print("Vault connection established with failsafe protocols\n")

        # Read and display content from classified_data.txt
        print("SECURE EXTRACTION:")
        content = file2.read()
        print(content)

        # Read security_protocols.txt and append its content to
        # classified_data.txt
        print("\nSECURE PRESERVATION:")
        content2 = file.read()
        file2.write(f"\n{content2}")
        print(content2)

    # Files automatically closed at the end of the context manager
    print("Vault automatically sealed upon completion\n")
    print("All vault operations completed with maximum security.")


if __name__ == '__main__':
    main()
