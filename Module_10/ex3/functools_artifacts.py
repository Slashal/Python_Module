#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  functools_artifacts.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 11:38:09 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:10:28 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import functools
import operator


def spell_reducer(spells: list[int], operation: str) -> int:
    """Reduce spell powers using the specified operation."""

    def minimum(x: int, y: int) -> int:
        """Return the minimum of two values."""
        if operator.lt(x, y) is True:
            return x
        return y

    def maximum(x: int, y: int) -> int:
        """Return the maximum of two values."""
        if operator.lt(x, y) is False:
            return x
        return y

    if operation != 'add' and operation != 'multiply' and operation != 'max'\
            and operation != 'min':
        return "Operation is false"
    else:
        if operation == 'add':
            return functools.reduce(operator.add, spells)
        elif operation == 'multiply':
            return functools.reduce(operator.mul, spells)
        elif operation == 'min':
            return functools.reduce(minimum, spells)
        elif operation == 'max':
            return functools.reduce(maximum, spells)


def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    """Return partial enchantments for common elements."""
    return dict(fire_enchant=functools.partial(base_enchantment, power=50,
                                               element='fire'),
                ice_enchant=functools.partial(base_enchantment, power=50,
                                              element='ice'),
                lightning_enchant=functools.partial(base_enchantment, power=50,
                                                    element='lightning'))


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:
    """Compute Fibonacci numbers with memoization."""
    if n == 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> callable:
    """Create and return a single-dispatch spell formatter."""

    @functools.singledispatch
    def default(arg: any) -> str:
        """Handle unsupported types."""
        return f"Unknown type ({type(arg).__name__})"

    @default.register(int)
    def _(damage_spell: int) -> str:
        """Handle integer damage spells."""
        return f"inflict {damage_spell} damage on the opponent"

    @default.register(str)
    def _(enchantment: str) -> str:
        """Handle string enchantment spells."""
        return f"Casts a {enchantment} on the opponent"

    @default.register(list)
    def _(multi_cast: list) -> str:
        """Handle list-based multi-cast spells."""
        return f"Multi-cast a spell {multi_cast} to the opponent"

    return default


def main() -> None:
    """Run manual tests for functools-based utilities."""
    spells = [10, 20, 90, 30, 50]
    print("\nTesting spell reducer...")
    print("Spells =", spells)
    print("Operation: max =", spell_reducer(spells, 'max'))
    print("Operation: min =", spell_reducer(spells, 'min'))
    print("Operation: add =", spell_reducer(spells, 'add'))
    print("Operation: multiply =", spell_reducer(spells, 'multiply'))

    print("\nTesting partial enchanter...")

    def base_enchantment(power: int, element: str, target: str) -> str:
        """Basic enchantment function used for partials."""
        if isinstance(target, str) is False:
            return "Target can't be another type than str"
        return f"Attacking {target} with {element} (power of {power})"

    enchanter = partial_enchanter(base_enchantment)
    print(enchanter['ice_enchant'](target='Michel'))
    print(enchanter['fire_enchant'](target='Michel'))
    print(enchanter['lightning_enchant'](target='Michel'))

    print("\nTesting memoized fibonacci...")
    print("Fib(10)", memoized_fibonacci(10))
    print("Fib(15)", memoized_fibonacci(15))

    print("Testing spell dispatcher...")
    dispatch = spell_dispatcher()
    print("\nInt: 10")
    print(dispatch(10))
    print("\nStr: Fireball")
    print(dispatch("Fireball"))
    lis = ["Fireball", "Lightning", "Ice shard"]
    print(f"\nList: {lis}")
    print(dispatch(lis))
    unknow = {}
    print(f"\nDict: {unknow}")
    print(dispatch(unknow))


if __name__ == "__main__":
    main()
