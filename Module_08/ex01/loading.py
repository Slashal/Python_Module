#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  loading.py                                        :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/06 17:59:20 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:01:15 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def main() -> None:

    check = True
    print('\nLOADING STATUS: Loading programs...\n')
    print('Checking dependencies:')
    try:
        import pandas as pd

        print(f"✅ pandas ({pd.__version__}) - Data manipulation ready")
    except ImportError:
        print("❌ pandas is missing.")
        check = False

    try:
        import requests

        print(f"✅ requests ({requests.__version__}) - Network access ready")
    except ImportError:
        print("❌ requests is missing.")
        check = False

    try:
        import matplotlib

        print(f"✅ matplotlib ({matplotlib.__version__} - Visualization ready")
    except ImportError:
        print("❌ matplotlib is missing.")
        check = False

    try:
        import numpy as np

        print(
            f"✅ numpy ({np.__version__})"
            "- Visualization ready")
    except ImportError:
        print("❌ numpy is missing.")
        check = False

    if check is True:
        import matplotlib.pyplot as plt
        print("\nAnalyzing Matrix data...")
        data = pd.Series(
            np.array(
                [
                    100,
                    125,
                    125,
                    84,
                    100,
                    125,
                    100,
                    100,
                    100,
                    100,
                    100,
                    100,
                    100,
                    100,
                ]
            ),
            index=[
                "printf",
                "gnl",
                "Libft",
                "ps",
                "Ex02",
                "B2b",
                "P00",
                "P01",
                "P02",
                "P03",
                "P04",
                "P05",
                "P06",
                "P07",
            ],
        )
        print(f'Processing {len(data)} data points...')
        plt.plot(data)
        plt.xlabel('Projets')
        plt.ylabel('Notes')
        print('Generating visualization...')
        plt.savefig('matrix_analysis.png')
        x = requests.get('https://42.fr/en/homepage/')
        print('Checking requests module :', x)

        print('\nAnalysis complete!')
        print('Results saved to: matrix_analysis.png')


if __name__ == '__main__':
    main()
