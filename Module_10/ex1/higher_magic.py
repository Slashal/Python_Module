#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  higher_magic.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/08 18:17:56 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:09:39 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def spell_combiner(spell1: callable, spell2: callable) -> callable:
    """Execute two spells and return their results as a tuple."""
    return (spell1(), spell2())


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    """Multiply the result of a spell by the given multiplier."""
    return base_spell() * multiplier


def conditional_caster(condition: callable, spell: callable) -> callable:
    """Cast a spell only if the condition is true."""
    if condition() is True:
        return spell()
    else:
        return "Spell fizzled"


def spell_sequence(spells: list[callable]) -> callable:
    """Cast a sequence of spells and return their results."""
    return [spell() for spell in spells]


def main() -> None:
    """Run manual tests for higher-order spells."""
    print("\nTesting spell combiner...")

    def fireball() -> str:
        return 'Fireball hits Dragon'

    def heal() -> str:
        return "Heals Dragon"

    fireball_result, heal_result = spell_combiner(fireball, heal)
    print(f"Combined spell result: {fireball_result}, {heal_result}")

    print("\nTesting power amplifier...")

    def fireball() -> int:
        return 10

    print(f"Original: {fireball()}, Amplified: {power_amplifier(fireball, 3)}")

    print("\nTesting conditional caster...")

    def condition_true() -> bool:
        return True

    def condition_false() -> bool:
        return False

    print("When condition is True:")
    print(conditional_caster(condition_true, heal))
    print("When condition is False:")
    print(conditional_caster(condition_false, heal))

    print("\nTesting spell sequence:")
    spells = [heal, fireball, heal]
    print(spell_sequence(spells))


if __name__ == "__main__":
    main()
