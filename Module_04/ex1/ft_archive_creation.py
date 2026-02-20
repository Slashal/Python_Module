#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_archive_creation.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 11:15:20 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 11:19:47 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def main() -> None:

    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")

    # Verify that 'new_discovery.txt' doesn't already exist
    try:
        print("Initializing new storage unit: new_discovery.txt")

        # Open file in 'x+' mode (create, write, read)
        file = open('new_discovery.txt', 'x+')
        print("Storage unit created successfully...\n")
        print("Inscribing preservation data...")

        # Write entries to the file
        file.write('[ENTRY 001] New quantum algorithm discovered\n')
        file.write('[ENTRY 002] Efficiency increased by 347%\n')
        file.write('[ENTRY 003] Archived by Data Archivist Hguesne\n')
        file.close()

    # File already exists, prevent data loss
    except FileExistsError:
        print("Error: File already exist")
        return

    # Reopen file for reading
    file = open('new_discovery.txt', 'r')
    content = file.read()
    print(content)
    file.close()

    # Display completion message
    print("Data inscription complete. Storage unit sealed.")
    print("Archive 'new_discovery.txt' ready for long-term preservation.")


if __name__ == '__main__':
    main()
