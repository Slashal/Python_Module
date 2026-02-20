#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  stream_processor.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 11:24:05 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 11:34:45 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from typing import Any, List
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    """Abstract base class for data processing.

    Defines the interface that all concrete processors must implement.
    """

    @abstractmethod
    def process(self, data: Any) -> str:
        """Process the input data and return a formatted result.

        Args:
            data: The data to be processed.

        Returns:
            A formatted string representation of the processed data.
        """
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Validate the input data.

        Args:
            data: The data to be validated.

        Returns:
            True if data is valid, False otherwise.
        """
        pass

    @abstractmethod
    def format_output(self, result: str) -> str:
        """Format the output string.

        Args:
            result: The result string to be formatted.

        Returns:
            The formatted result string.
        """
        pass


class NumericProcessor(DataProcessor):
    """Processor for numeric data.

    Computes the sum and average of numeric values.
    """

    def process(self, data: List[int]) -> str:
        """Process a list of numeric values.

        Args:
            data: A list of numeric values.

        Returns:
            A formatted string with size, sum, and average of the data.
        """
        if self.validate(data) is True:
            size = len(data)
            summ = sum(data)
            avg = summ / size
            preresult = f"{size}, {summ}, {avg}"
            result = self.format_output(preresult)
            return result

        else:
            result = "Error: Numerical data is incorrect"
            return result

    def validate(self, data: List[int]) -> bool:
        """Validate that all elements in the list are numeric.

        Args:
            data: A list to be validated.

        Returns:
            True if all elements are numeric, False otherwise.
        """
        try:
            for num in data:
                num + 42
            return True

        except Exception as e:
            print(f"Numerical data is incorrect (Error: {e})")
            return False

    def format_output(self, result: str) -> str:
        """Format the result string with a prefix.

        Args:
            result: The result string to format.

        Returns:
            The result string prefixed with 'Output: '.
        """
        data = result.split(', ')
        return f"Processed {data[0]} numeric values, sum={data[1]}, " + \
               f"avg={data[2]}"


class TextProcessor(DataProcessor):
    """Processor for text data.

    Counts characters and words in text input.
    """

    def process(self, data: str) -> str:
        """Process a text string.

        Args:
            data: A text string to process.

        Returns:
            A formatted string with character and word counts.
        """
        if self.validate(data) is True:
            size = len(data)
            count = len(data.split(' '))
            result = f"{size}, {count}"
            result = self.format_output(result)
            return result

        else:
            result = "Error: Text data is incorrect"
            return result

    def validate(self, data: str) -> bool:
        """Validate that the data is a string.

        Args:
            data: The data to be validated.

        Returns:
            True if data is a string, False otherwise.
        """
        try:
            data + "forty-two"
            return True

        except Exception as e:
            print(f"Text data is incorrect (Error: {e})")
            return False

    def format_output(self, result: str) -> str:
        """Format the result string with a prefix.

        Args:
            result: The result string to format.

        Returns:
            The result string prefixed with 'Output: '.
        """
        data = result.split(', ')
        result = f"Processed text: {data[0]} characters, {data[1]} words"
        return result


class LogProcessor(DataProcessor):
    """Processor for log entries.

    Parses and formats log messages with level detection.
    """

    def process(self, data: str) -> str:
        """Process a log entry string.

        Args:
            data: A log entry string in format 'LEVEL: message'.

        Returns:
            A formatted log message with alert markers for ERROR level.
        """
        if self.validate(data) is True:
            result = self.format_output(data)
            return result

        else:
            result = "Error: Log data is incorrect"
            result = self.format_output(result)
            return result

    def validate(self, data: str) -> bool:
        """Validate that log data has correct format.

        Args:
            data: The log entry to validate.

        Returns:
            True if data is in 'LEVEL: message' format, False otherwise.
        """
        try:
            if len(data.split(': ')) != 2:
                return False

            else:
                data + "forty-two"
                return True

        except Exception as e:
            print(f"Log data is incorrect (Error: {e})")
            return False

    def format_output(self, result: str) -> str:
        """Format the result string with a prefix.

        Args:
            result: The result string to format.

        Returns:
            The result string prefixed with 'Output: '.
        """
        preresult = result.split(': ')
        if preresult[0] == "ERROR":
            result = f"[ALERTE] {preresult[0]} level detected: {preresult[1]}"

        else:
            result = f"{preresult[0]}: {preresult[1]}"

        return result


def main() -> None:

    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===")

    # Initialisation of necessary data
    numeric_data = [1, 2, 3, 4, 5]
    text_data = "Hello Nexus World"
    log_data = "ERROR: Connection timeout"
    data = {NumericProcessor(): numeric_data, TextProcessor(): text_data,
            LogProcessor(): log_data}

    print("\nInitializing Numeric Processor...")
    nproc = NumericProcessor()

    print(f"Processing data: {numeric_data}")
    if nproc.validate(numeric_data) is True:
        print("Validation: Numeric data verified")

    print(f"Output: {nproc.process(numeric_data)}")

    print("\nInitializing Text Processor...")
    tproc = TextProcessor()

    print(f"Processing data: {text_data}")
    if tproc.validate(text_data) is True:
        print("Validation: Text data verified")

    print(f"Output: {tproc.process(text_data)}")

    print("\nInitializing Log Processor...")
    lproc = LogProcessor()

    print(f"Processing data: {log_data}")
    if lproc.validate(log_data) is True:
        print("Validation: Log data verified")

    print(f"Output: {lproc.process(log_data)}")

    print("\n=== Polymorphic Processing Demo ===\n")

    # Demonstration of polymorphic usage
    i = 1
    for processor, dataproc in data.items():
        output = processor.process(dataproc)
        print(f"Result {i}: {output}")
        i += 1


if __name__ == "__main__":
    main()
