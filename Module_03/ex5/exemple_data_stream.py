#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  exemple_data_stream.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 04:58:20 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 05:02:55 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
import time
from typing import Generator


def ft_prime() -> Generator[int, None, None]:
    a = 1
    while True:
        count = 0
        for i in range(1, a + 1):
            if (a % i) == 0:
                count += 1
        if count == 2:
            yield a
        a += 1


def ft_fibonacci() -> Generator[int, None, None]:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def fibonacci_mem(limit: int) -> list:
    a, b = 0, 1
    count = 0
    result = []
    while count < limit:
        a, b = b, a + b
        result.append(a)
        count += 1
    return (result)


def ft_prime_mem(limit: int) -> list:
    a = 1
    result = []
    count2 = 0

    while count2 < limit:
        count = 0
        for i in range(1, a + 1):
            if (a % i) == 0:
                count += 1
        if count == 2:
            result.append(a)
            count2 += 1
        a += 1
    return result


def main() -> None:
    print("\n=== Generator Demonstration ===")
    start = time.process_time()

    fibonacci_limit = 1000
    fibonacci_number = ft_fibonacci()

    print(f"Fibonacci sequence (first {fibonacci_limit}):", end=' ')
    for number in range(fibonacci_limit):
        if number < fibonacci_limit - 1:
            print(next(fibonacci_number), end=", ")
        else:
            print(next(fibonacci_number))

    prime_limit = 1000
    prime_number = ft_prime()

    print(f"Prime numbers (first {prime_limit}):", end=" ")
    for number in range(prime_limit):
        if number < prime_limit - 1:
            print(next(prime_number), end=", ")
        else:
            print(next(prime_number))

    end = time.process_time()
    processing_time = end-start
    print(f"\n\nProcessing time (stream): {processing_time} seconds")

    start = time.process_time()
    fibo = fibonacci_mem(fibonacci_limit)

    print("Fibonacci number: ", fibo)
    prime = ft_prime_mem(prime_limit)

    print("Prime number: ", prime)
    end = time.process_time()
    processing_time = end-start
    print(f"\n\nProcessing time (stock): {processing_time} seconds")


if __name__ == '__main__':
    main()
