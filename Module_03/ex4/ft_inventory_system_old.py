#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_inventory_system_old.py                        :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:35:19 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 04:50:21 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def ft_transac(player1: dict, player2: dict, item: dict,
               quantity: int) -> bool:
    """Do a transaction between two players

    Args:
        player1 (dict): player 1 inventory
        player2 (dict): player 2 inventory
        item (dict): item dictionary from the database
        quantity (int): quantity to transfer
    Returns:
        bool: if returning 0 -> transaction failed
              if returning 1 -> transaction success
    """
    transaction = 0
    item_name = item.get('name')

    for value in player1.values():
        if value.get('name') == item.get('name'):
            if value.get('quantity') >= quantity:
                value.update([('quantity', value.get('quantity') - quantity)])
                transaction = 1
                break

    if transaction == 0:
        print("Not enought potion in Alice's inventory, \
Transaction cancelled!")

    else:
        transaction = 0

        for value in player2.values():
            if value.get('name') == item.get('name'):
                value.update([('quantity', value.get('quantity') + quantity)])
                transaction = 1
                break

        if transaction == 0:
            player2.update([(item_name, item)])
            player2[item.get('name')]['quantity'] = quantity
            transaction = 1

        if transaction == 1:
            print("Transaction successful!")
    return transaction


def inventory_value(player: dict) -> int:
    """Do a total inventory value

    Args:
        player (dict): player inventory
    Returns:
        int: total inventory value
    """
    player_value = 0

    for item in player.values():
        player_value += (item.get('price') * item.get('quantity'))
    return player_value


def inventory_count(player: dict) -> int:
    """Do a total inventory count

    Args:
        player (dict): player inventory
    Returns:
        int: total inventory count
    """
    count = 0

    for item in player.values():
        count += item.get('quantity')
    return count


def show_inventory(player: dict) -> None:
    """Display few inventory data

    Args:
        player (dict): player inventory
    """

    player_weapon_count = 0
    player_consumable_count = 0
    player_armor_count = 0

    player_inventory_value = inventory_value(player)
    item_count = inventory_count(player)

    for item in player.values():
        print(f"{item.get('name')} ({item.get('type')}, {item.get('rarity')}" +
              f"):{item.get('quantity')}x @ {item.get('price')} gold each =" +
              f" {item.get('price') * item.get('quantity')}")

        if item.get('type') == 'weapon':
            player_weapon_count += item.get('quantity')
        elif item.get('type') == 'consumable':
            player_consumable_count += item.get('quantity')
        elif item.get('type') == 'armor':
            player_armor_count += item.get('quantity')

    print(f"\nInventory values: {player_inventory_value} gold")
    print(f"Item count: {item_count} items")
    print(f"Categories: weapon({player_weapon_count}), consumable" +
          f"({player_consumable_count}), armor({player_armor_count})")


def inventory_analitics(player1: dict, player2: dict,
                        player1_name: str, player2_name: str) -> None:
    """Compare two inventory from two different player

    Args:
        player1 (dict): player 1 inventory
        player2 (dict): player 2 inventory
        player1_name (str): player 1 name
        player2_name (str): player 2 name
    """

    player1_inventory_value = inventory_value(player1)
    player1_item_count = inventory_count(player1)
    player2_inventory_value = inventory_value(player2)
    player2_item_count = inventory_count(player2)

    if player1_inventory_value > player2_inventory_value:
        print(f"Most valuable player: {player1_name} " +
              f"({player1_inventory_value} gold)")
    elif player1_inventory_value < player2_inventory_value:
        print(f"Most valuable player: {player2_name} " +
              f"({player2_inventory_value} gold)")
    else:
        print("Both player have the same inventory value " +
              f"({player1_inventory_value})")

    if player1_item_count > player2_item_count:
        print(f"Most items: {player1_name} ({player1_item_count} items)")
    elif player1_item_count < player2_item_count:
        print(f"Most items: {player2_name} ({player2_item_count} items)")
    else:
        print("Both player have the same number of items " +
              f"({player1_item_count})")

    print(f"Rarest items: {rarest_item(player1)}, {rarest_item(player2)}")


def rarest_item(player: dict) -> str:
    """Select the rarest item from player's inventory

    Args:
        player (dict): player inventory
    Returns:
        str: rarest item name
    """
    price = 0
    for value in player.values():
        if price < value.get('price'):
            price = value.get('price')
            item = value.get('name')
    return item


def main() -> None:

    print("=== Player Inventory System ===\n")

    # Initialise the database who containing all items
    database = {
        'sword': {'name': 'sword', 'rarity': 'rare',
                  'quantity': 0, 'price': 500, 'type': 'weapon'},
        'potion': {'name': 'potion', 'rarity': 'common',
                   'quantity': 0, 'price': 50, 'type': 'consomable'},
        'shield': {'name': 'shield', 'rarity': 'uncommon',
                   'quantity': 0, 'price': 200, 'type': 'armor'},
        'magic_ring': {'name': 'magic_ring', 'rarity': 'uncommon',
                       'quantity': 0, 'price': 250, 'type': 'armor'}
    }

    # Initiate alice's inventory
    alice = {
        'sword': {'name': 'sword', 'rarity': 'rare', 'quantity': 1,
                  'price': 500, 'type': 'weapon'},
        'potion': {'name': 'potion', 'rarity': 'common',
                   'quantity': 5, 'price': 50, 'type': 'consumable'},
        'shield': {'name': 'shield', 'rarity': 'uncommon', 'quantity': 1,
                   'price': 200, 'type': 'armor'}
    }

    # Initiate bob's inventory
    bob = {
        'magic_ring': {'name': 'magic_ring', 'rarity': 'uncommon',
                       'quantity': 1, 'price': 250, 'type': 'armor'}
    }

    # Display alice's inventory
    print("=== Alice's Inventory ===")
    show_inventory(alice)
    print()

    # Remove 2 potions from alice's inventory and add them to bob's inventory
    print("=== Transaction: Alice gives Bob 2 potions ===")
    transaction = ft_transac(alice, bob, database.get('potion'), 2)
    print()

    # Check if the transaction succed
    if transaction == 1:
        print("=== Updated Inventories ===")

        # Display the quantity of potion update
        print(f"Alice potions: {alice.get('potion').get('quantity')}")
        print(f"Bob potions: {bob.get('potion').get('quantity')}")
        print()

        print("=== Inventory Analytics ===")
        inventory_analitics(alice, bob, 'Alice', 'Bob')


if __name__ == '__main__':
    main()
