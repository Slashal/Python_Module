#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_inventory_system.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:51:17 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:55:47 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import sys


class ItemError(Exception):
    """Exception raised when an invalid item is encountered."""


class ArgvError(Exception):
    """Exception raised for invalid command line arguments."""


def isinmyinventory(inventory: dict, item: str) -> bool:
    """Check if an item exists in the inventory.

    Args:
        inventory: Dictionary containing inventory items.
        item: Name of the item to search for.

    Returns:
        True if item is found in inventory, False otherwise.
    """
    for i in inventory:
        if item == i:
            return True
    return False


def print_values_exemple(inventory: dict) -> list:
    """Extract quantity values from inventory items.

    Args:
        inventory: Dictionary containing inventory items with quantities.

    Returns:
        List of quantity values for all items.
    """
    result = []
    [result.append(i['quantity']) for i in inventory.values()]
    return result


def print_values(inventory: dict) -> list:
    """Extract all values from inventory dictionary.

    Args:
        inventory: Dictionary containing inventory items.

    Returns:
        List of all values in the inventory.
    """
    result = []
    [result.append(i) for i in inventory.values()]
    return result


def print_keys(inventory: dict) -> list:
    """Extract all keys from inventory dictionary.

    Args:
        inventory: Dictionary containing inventory items.

    Returns:
        List of all keys in the inventory.
    """
    result = []
    [result.append(i) for i in inventory.keys()]
    return result


def get_restock(inventory: dict) -> list:
    """Identify items that need restocking.

    Args:
        inventory: Dictionary containing inventory items with quantities.

    Returns:
        List of item types that have quantity less than or equal to 1.
    """
    result = []
    [result.append(i['type'])
     for i in inventory.values() if i['quantity'] <= 1]

    return result


def get_cat(inventory: dict, rarity: str) -> dict:
    """Filter inventory items by rarity category.

    Args:
        inventory: Dictionary containing inventory items.
        rarity: Rarity level to filter by.

    Returns:
        Dictionary mapping item types to quantities for the given rarity.
    """
    result = {}
    for i in inventory.values():
        if i.get('rarity') == rarity:
            result[i.get('type')] = i.get('quantity')
    return result


def get_stats(inventory: dict) -> dict:
    """Compute aggregate statistics for the inventory.

    Args:
        inventory: Dictionary of inventory items with
        their properties and quantities.

    Returns:
        Dictionary containing total quantity, number of item types,
        the most and least abundant item types.
    """
    stats = {}
    temp = 0
    temp1 = 100000
    count = 0
    stats['types'] = len(inventory)

    for item in inventory.values():
        if item['quantity'] > temp:
            temp = item['quantity']

        if item['quantity'] < temp1:
            temp1 = item['quantity']
        count += item['quantity']

    for item in inventory.values():
        if temp == item['quantity']:
            stats['most'] = item['type']

        if temp1 == item['quantity']:
            stats['least'] = item['type']

    stats['total'] = count
    return stats


def processing_args(args: list) -> list:
    """Process command line arguments to filter valid item entries.

    Args:
        args: List of command line arguments.

    Returns:
        List of arguments containing ':' separator.
    """
    result = []
    [result.append(item) for item in args if len(item.split(':')) != 1]
    return result


def check_item_value(argv: list, database: dict) -> bool:
    """Validate item names and quantities from arguments.

    Args:
        argv: List of item:quantity strings to validate.
        database: Dictionary of valid items.

    Returns:
        True if all items are valid, False otherwise.
    """
    try:
        for item in argv:
            check = False
            temp = item.split(':')
            int(temp[1]) + 42

            for d in database:
                if d == temp[0]:
                    check = True

            if check is False:
                raise ItemError

        return True

    except TypeError:
        print("Error: The quantity entered is not a number. Please try again.")
        return False

    except ItemError:
        print("\nError: The name of the item entered is not available in " +
              "the database. Please try again with one of the following " +
              "items: potion, sword, shield, armor, helmet")
        return False


def add_inventory(argv: list, database: dict) -> dict:
    """Create inventory from command line arguments.

    Args:
        argv: List of item:quantity strings.
        database: Dictionary containing item definitions.

    Returns:
        Dictionary mapping item names to their properties and quantities,
        or None if validation fails.
    """
    if check_item_value(argv, database) is False:
        return

    inventory = {}

    for item in argv:
        temp = item.split(':')
        inventory[temp[0]] = {'type': database[temp[0]]['type'],
                              'quantity': int(temp[1]),
                              'value': database[temp[0]]['value'],
                              'rarity': database[temp[0]]['rarity']}

    return inventory


def main(argv: list) -> None:
    """Execute the inventory management system.

    Processes command line arguments as item:quantity pairs, creates an
    inventory, and displays comprehensive statistics including item counts,
    rarity categories, and restocking recommendations.

    Args:
        argv: Command line arguments containing item:quantity pairs.
    """

    database = {
        'potion': {'type': 'potion',
                   'value': 200,
                   'rarity': 'moderate'},
        'sword': {'type': 'sword',
                  'value': 1500,
                  'rarity': 'rare'},
        'shield': {'type': 'shield',
                   'value': 800,
                   'rarity': 'rare'},
        'armor': {'type': 'armor',
                  'value': 1000,
                  'rarity': 'rare'},
        'helmet': {'type': 'helmet',
                   'value': 600,
                   'rarity': 'rare'}
    }

    item = processing_args(argv)

    if len(item) == 0:
        print("Error: No argument was entered as a parameter.")
        return

    print("=== Inventory System Analysis ===")
    inventory = add_inventory(item, database)
    if inventory is None:
        return
    stats = get_stats(inventory)
    print("Total items in inventory:", stats['total'])
    print("Unique item types:", stats['types'])
    print("\n=== Current Inventory ===")

    [print(f"{i.get('type')}: {i.get('quantity')} units " +
           f"({round(i.get('quantity')/stats.get('total')*100, 1)})")
        for i in sorted(inventory.values(), key=lambda
                        value: value['quantity'], reverse=True)]

    print("\n=== Inventory Statistics ===")
    if inventory[stats['most']]['quantity'] > 1:
        print(f"Most abundant: {stats.get('most')} " +
              f"({inventory.get(stats.get('most')).get('quantity')} units)")
    else:
        print(f"Most abundant: {stats.get('most')} " +
              f"({inventory.get(stats.get('most')).get('quantity')} unit)")

    if inventory[stats['least']]['quantity'] > 1:
        print(f"Least abundant: {stats.get('least')} " +
              f"({inventory.get(stats.get('least')).get('quantity')} units)")
    else:
        print(f"Least abundant: {stats.get('least')} " +
              f"({inventory.get(stats.get('least')).get('quantity')} unit)")

    print("\n=== Item Categories ===")
    print("Moderate:", get_cat(inventory, 'moderate'))
    print("Scarce:", get_cat(inventory, 'rare'))

    print("\n=== Management Suggestions ===")
    print("Restock needed:", get_restock(inventory))

    print("\n=== Dictionary Properties Demo ===")
    print("Dictionary keys:", print_keys(inventory))
    print("Dictionary values:", print_values(inventory))
    # print("Dictionary values:", print_values_exemple(inventory))
    print("Sample lookup - 'sword' in inventory:",
          isinmyinventory(inventory, 'sword'))


if __name__ == '__main__':
    main(sys.argv)
