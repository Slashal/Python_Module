#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  decorator_mastery.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 21:24:24 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:18:52 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import time
import functools


def spell_timer(func: callable) -> callable:
    """Measure and display the execution time of a spell."""
    @functools.wraps(func)
    def wrapper(*args: any, **kwargs: any) -> any:
        """Wrap the spell to measure elapsed time."""
        s_time = time.time()
        print("Casting", func.__name__)
        result = func(*args, **kwargs)
        e_time = time.time()
        print(f"Spell completed in {round(e_time - s_time, 2)} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> callable:
    """Create a decorator that enforces a minimum power."""
    def validate(func: callable):
        @functools.wraps(func)
        def wrapper(*arg: any, **kwargs: any) -> any:
            """Check power in arguments and call the spell if valid."""
            if arg[0] >= min_power:
                return func(*arg, **kwargs)
            else:
                return "Insufficient power for this spell"
        return wrapper
    return validate


def retry_spell(max_attempts: int) -> callable:
    """Create a decorator that retries a spell on failure."""
    def retry(func: callable):
        @functools.wraps(func)
        def wrapped(*arg: any, **kwargs: any) -> any:
            """Execute the wrapped function with retry logic."""
            attempts = 1
            while attempts <= max_attempts:
                try:
                    time.sleep(0.5)
                    print(".", end='', flush=True)
                    time.sleep(0.5)
                    print(".", end='', flush=True)
                    time.sleep(0.5)
                    print(".", end='', flush=True)
                    time.sleep(0.5)
                    print(' ', flush=True)
                    result = func(attempts)
                    return result
                except Exception:
                    print("Spell failed, retrying...", end='')
                    print(f" (attempt {attempts}/{max_attempts})")
                    attempts += 1
        return wrapped
    return retry


def check_isspace_isalpha(string: str) -> bool:
    """Return True if the string contains only letters or spaces."""
    for ch in string:
        if ch.isspace() is False and ch.isalpha() is False:
            return False
    return True


class MageGuild:
    """Represent a guild that validates mages and their spells."""
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """Validate a mage name with letters/spaces and length >= 3."""
        if len(name) >= 3 and check_isspace_isalpha(name) is True:
            return True
        return False

    def cast_spell(self, spell_name: str, power: int) -> str:
        """Cast a spell if power meets the required threshold."""
        @power_validator(min_power=10)
        def validate_power(power: int) -> str:
            """Validate power and return the spell casting message."""
            return f"Successfully cast {spell_name} with {power} power"
        return validate_power(power)


def fireball() -> str:
    """Simulate a fireball spell."""
    time.sleep(0.1)
    return "Fireball cast!"


@retry_spell(5)
def again(nb: int) -> str:
    """Trigger a failing spell to demonstrate retries."""
    if nb == 5:
        return "Function succed, number of attempt is 5"
    else:
        raise ValueError


def main() -> None:
    """Run manual tests for the decorators and guild logic."""

    print("\nTesting spell timer...")
    print("Result:", spell_timer(fireball)())

    print("\nTesting MageGuild...")
    mage = MageGuild()
    print("With incorrect mage name:")
    print("Input: 'forty_two 42' =", mage.validate_mage_name("forty_two 42"))
    print("Input: '' =", mage.validate_mage_name(""))

    print("\nWith valid mage name:")
    print("Input 'forty two':", mage.validate_mage_name("forty two"))

    print("\nCast spell with sufficient power")
    print(mage.cast_spell('Fireball', 15))

    print("\nCast spell with insufficient power")
    print(mage.cast_spell('Fireball', 5))

    print("\nTesting retry spell...")
    print(again(1))


if __name__ == '__main__':
    main()
