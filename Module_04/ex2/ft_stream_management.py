#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_stream_management.py                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 11:16:10 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 11:17:49 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import sys


def main() -> None:

    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

    # Collect input with stdin and input(). Input also uses stdin.
    sys.stdout.write("Input Stream active. Enter archivist ID: ")
    sys.stdout.flush()
    archivist_id = sys.stdin.readline().rstrip('\n')
    status_report = input("Input Stream active. Enter status report: ")

    # displays text with stdout and print for standard outputs
    # and stderr for error messages
    sys.stdout.write(f"\n[STANDARD] Archive status from {archivist_id}:" +
                     f" {status_report}\n")
    sys.stderr.write("[ALERT] System diagnostic: " +
                     "Communication channels verified\n")
    print("[STANDARD] Data transmission complete\n")

    print("Three-channel communication test successful.")


if __name__ == '__main__':
    main()
