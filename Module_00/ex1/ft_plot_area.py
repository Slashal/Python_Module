#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plot_area.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 02:16:03 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 02:16:06 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_plot_area() -> None:
    """Calculate and display the area of a garden plot.
    """
    length = int(input("Enter lenght: "))
    width = int(input("Enter width: "))
    print("Plot area: ", length*width)


def main() -> None:
    ft_plot_area()


# if __name__ == "__main__":
#     main()
