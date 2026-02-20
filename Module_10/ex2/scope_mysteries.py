#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  scope_mysteries.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/08 19:30:03 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:10:23 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def mage_counter() -> callable:
    """Return a counter function that increments on each call."""
    count = 0

    def counter() -> int:
        """Increment and return the internal count."""
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> callable:
    """Return a function that accumulates power by 10 each call."""
    power = initial_power

    def accumulate_power() -> int:
        """Increase and return the accumulated power."""
        nonlocal power
        power += 10
        return power

    return accumulate_power


def enchantment_factory(enchantment_type: str) -> callable:
    """Create an enchantment function for the given type."""
    enchantment = enchantment_type

    def item_enchantment(item_name: str) -> str:
        """Return the enchanted item name."""
        return enchantment + " " + item_name

    return item_enchantment


def memory_vault() -> dict[str, callable]:
    """Return a key-value memory vault with store and recall methods."""
    dictionnary = {}

    def store(key: any, value: any) -> None:
        """Store a value under the given key."""
        dictionnary[key] = value

    def recall(key: any) -> any:
        """Recall a value by key or return an error message."""
        try:
            return dictionnary[key]
        except KeyError:
            return "Memory not found"

    return {"store": store, "recall": recall}


def main() -> None:
    """Run manual tests for closure-based utilities."""

    print("\nTesting mage counter...")
    call = mage_counter()
    print("Call 1:", call())
    print("Call 2:", call())
    print("Call 3:", call())

    print("\nTesting spell accumulator ...")
    initial_power = 100
    print("Initial power:", initial_power)
    acc = spell_accumulator(initial_power)
    print("Call 1:", acc())
    print("Call 2:", acc())
    print("Call 3:", acc())

    print("\nTesting enchantment factory:")
    print("Factory: Flaming, Frozen")
    print("Item: Sword")
    flame = enchantment_factory('Flaming')
    froze = enchantment_factory('Frozen')
    print(flame('Sword'))
    print(froze('Sword'))
    print("\nFactory: Flaming, Frozen")
    print("Item: Shield")
    print(flame('Shield'))
    print(froze('Shield'))

    print("\nTesting memory vault ...")
    key = 'vault'
    value = 'my data is protected'
    dic = memory_vault()
    print(f"Key: {key}, Value: {value}")
    dic['store'](key, value)
    print("\nStore data in vault:")
    print(f"dic['store']({key}, {value})")

    print("\nAcess to the data:")
    print(f"dic['recall']({key}) = {dic['recall'](key)}")

    print("\nAttempting to access an incorrect key:")
    print(f"dic['recall'](invalid) = {dic['recall']('invalid')}")


if __name__ == "__main__":
    main()
