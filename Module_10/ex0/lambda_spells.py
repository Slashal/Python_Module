#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  lambda_spells.py                                  :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/08 14:23:00 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:08:32 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    """Sort artifacts by descending power."""
    return sorted(artifacts, key=lambda value: value['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    """Filter mages with power greater than or equal to min_power."""
    return list(filter(lambda x: x['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    """Format spell names with surrounding asterisks."""
    return list(map(lambda x: '* ' + x + ' *', spells))


def mage_stats(mages: list[dict]) -> dict:
    """Return max, min, and average power for a list of mages."""
    return {
        "max_power": max(mages, key=lambda x: x["power"])['power'],
        "min_power": min(mages, key=lambda x: x["power"])['power'],
        "avg_power": round(sum(list(map(lambda x: x['power'], mages)))
                           / len(mages), 2)
    }


def main() -> None:
    """Run manual tests for the lambda-based utilities."""

    try:
        min_power = int(input('Please enter min power: '))
    except Exception:
        print('Min power is a integer, try again')
        exit()
    artifacts = [{'name': 'Lightning Rod', 'power': 80, 'type': 'weapon'},
                 {'name': 'Light Prism', 'power': 91, 'type': 'accessory'},
                 {'name': 'Wind Cloak', 'power': 78, 'type': 'relic'},
                 {'name': 'Light Prism', 'power': 77, 'type': 'relic'}]
    mages = [{'name': 'Rowan', 'power': 80, 'element': 'lightning'},
             {'name': 'Jordan', 'power': 67, 'element': 'water'},
             {'name': 'Sage', 'power': 100, 'element': 'lightning'},
             {'name': 'Casey', 'power': 97, 'element': 'wind'},
             {'name': 'Ember', 'power': 90, 'element': 'ice'}]
    spells = ['shield', 'darkness', 'fireball', 'freeze']

    print("\nSort artifacts by power (descending order):")
    artifacts = artifact_sorter(artifacts)
    for artifact in artifacts:
        print(artifact)

    print(f"\nFilter mages by power (>={min_power}):")
    filter_mage = power_filter(mages, min_power)
    for mage in filter_mage:
        print(mage)

    print("\nTransform spells name in format: '* name *'")
    spells = spell_transformer(spells)
    for spell in spells:
        print(spell)

    print("\nDisplay the power max, min and average:")
    print(mage_stats(filter_mage))


if __name__ == '__main__':
    main()
