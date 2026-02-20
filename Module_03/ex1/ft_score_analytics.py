#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_score_analytics.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:32:53 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:32:56 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import sys


def display_score_stats(score: list) -> None:
    """Display different score stats

    Args:
        score (list): all the player's score
    """

    print(f"Scores processed: {score}")
    print(f"Total players: {len(score)}")
    print(f"Total score: {sum(score)}")
    print(f"Average score: {sum(score) / len(score)}")
    print(f"High score: {max(score)}")
    print(f"Low score: {min(score)}")
    print(f"Score range: {max(score) - min(score)}")


def main() -> None:
    """Analyze and display player score statistics.

    Processes command line arguments as individual player scores and computes
    various statistical metrics including total, average, high, and low scores.
    Handles invalid input gracefully with appropriate error messages.
    """
    print("=== Player Score Analytics ===")

    # Calculate the number of arg
    lenght = len(sys.argv)

    # Return an error message if the program name is the only arg given
    if lenght == 1:
        print("No scores provided. Usage: " +
              "python3 ft_score_analytics.py <score1> <score2> ...")
    else:
        # Put the scores given in arg into a score list
        score = []

        try:
            i = 1
            while i < lenght:
                score.append(int(sys.argv[i]))
                i += 1

        except ValueError:
            print(f"\n[ValueError]: {sys.argv[i]} is not an int, " +
                  "the program will continue with score processed")
            if len(score) == 0:
                return

        # Display few score stats
        display_score_stats(score)


if __name__ == '__main__':
    main()
