#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  data_stream.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 11:34:13 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 11:41:04 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class DataStream(ABC):
    """Abstract base class for data stream processing.

    Defines the interface for different types of data streams.
    """

    def __init__(self, stream_id: str) -> None:
        """Initialize a DataStream instance.

        Args:
            stream_id: Unique identifier for the stream.
        """
        self._stream_id = stream_id

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        """Process a batch of data.

        Args:
            data_batch: List of data items to process.

        Returns:
            A string with processing results.
        """
        pass

    @abstractmethod
    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter data based on optional criteria.

        Args:
            data_batch: List of data items to filter.
            criteria: Optional filtering criteria.

        Returns:
            Filtered list of data items.
        """
        pass

    @abstractmethod
    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Get statistics about processed data.

        Returns:
            Dictionary containing statistical information.
        """
        pass


class SensorStream(DataStream):
    """Stream processor for environmental sensor data.

    Handles temperature, humidity, and pressure readings.
    """

    def __init__(self, stream_id: str) -> None:
        """Initialize a SensorStream instance.

        Args:
            stream_id: Unique identifier for the sensor stream.
        """
        super().__init__(stream_id)
        self.type = "Environmental Data"
        self.__temp = []
        self.__reading = 0
        self.__avg = 0
        self.__critical = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        """Process a batch of sensor data and calculate statistics.

        Args:
            data_batch: List of sensor readings in format 'type:value'.

        Returns:
            String containing processed readings count and average temperature.
        """
        data = self.filter_data(data_batch)

        if self.check_data(data) is False:
            return

        else:
            for d in data:
                data_tronc = d.split(':')
                if data_tronc[0] == 'temp':
                    self.__temp.append(float(data_tronc[1]))
                self.__reading += 1

            stats = self.get_stats()
            return f"{stats['operation']} readings processed, " +\
                   f"avg temp: {stats['average']}°C"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter sensor data by type or criteria.

        Args:
            data_batch: List of data items to filter.
            criteria: Optional list of sensor types to filter by.

        Returns:
            Filtered list of sensor readings.
        """
        result = []
        if criteria is None:
            [result.append(data) for data in data_batch
             if data.split(':')[0] == 'temp'
             or data.split(':')[0] == 'humidity'
             or data.split(':')[0] == 'pressure']
            return result

        else:
            crit = []
            [crit.append(c) for c in criteria
             if c == 'temp'
             or c == 'humidity'
             or c == 'pressure']

            for data in data_batch:
                [result.append(data) for c in crit
                 if data.split(':')[0] == c]

            self.__critical += len(result)
            return result

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Retrieve statistics about processed sensor data.

        Returns:
            Dictionary with data type, average temperature, operation count,
            and critical alerts.
        """
        self.__avg = sum(self.__temp) / len(self.__temp)
        return {
            'data_type': 'Sensor data',
            'average': self.__avg,
            'operation_type': 'readings',
            'operation': self.__reading,
            'critical': self.__critical
        }

    def check_data(self, data: List[str]) -> bool:
        """Validate sensor data format.

        Args:
            data: List of sensor readings to validate.

        Returns:
            True if data is valid, False otherwise.
        """
        try:
            [float(d.split(':')[1]) + 4.2 if d.split(':')[0] == 'temp'
             else int(d.split(':')[1]) + 42 for d in data]

            if len(data) == 0:
                print("No data to process")
                return False

        except Exception:
            print("The data is not in the correct format " +
                  "(temp:float, humidity:int, pressure:int)")
            return False


class TransactionStream(DataStream):
    """Stream processor for financial transactions.

    Tracks buy and sell operations and calculates net flow.
    """

    def __init__(self, stream_id: str) -> None:
        """Initialize a TransactionStream instance.

        Args:
            stream_id: Unique identifier for the transaction stream.
        """
        super().__init__(stream_id)
        self.type = 'Financial Data'
        self.__unit = 0
        self.__operation = 0
        self.__large = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        """Process a batch of transactions and calculate net flow.

        Args:
            data_batch: List of transactions in format 'type:amount'.

        Returns:
            String containing operation count and net flow in units.
        """
        data = self.filter_data(data_batch)

        if self.check_data(data) is False:
            return

        for d in data:
            if d.split(':')[0] == 'buy':
                self.__unit += int(d.split(':')[1])

            else:
                self.__unit -= int(d.split(':')[1])
            self.__operation += 1

        stats = self.get_stats()

        if stats['units'] < 0:
            return f"{stats['operation']} operations, net flow: " +\
                   f"-{stats['units']} units"

        else:
            return f"{stats['operation']} operations, net flow: " +\
                   f"+{stats['units']} units"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter transactions by type or amount threshold.

        Args:
            data_batch: List of transaction strings to filter.
            criteria: Optional list containing amount threshold.

        Returns:
            Filtered list of transactions.
        """
        result = []

        if criteria is None:
            [result.append(data) for data in data_batch
             if data.split(':')[0] == 'sell'
             or data.split(':')[0] == 'buy']
            return result

        else:
            crit = []
            [crit.append(c) for c in criteria if isinstance(c, int) is True]
            [result.append(data) for data in data_batch
             if (data.split(':')[0] == 'sell'
             or data.split(':')[0] == 'buy')
             and int(data.split(':')[1]) > crit[0]]
            self.__large += len(result)
            return result

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Retrieve statistics about processed transactions.

        Returns:
            Dictionary with data type, net units, operation count,
            and large transaction count.
        """
        return {
            'data_type': 'Transaction data',
            'units': self.__unit,
            'operation_type': 'operations',
            'operation': self.__operation,
            'critical': self.__large
        }

    def check_data(self, data: List[str]) -> bool:
        """Validate transaction data format.

        Args:
            data: List of transactions to validate.

        Returns:
            True if data is valid, False otherwise.
        """
        try:
            [int(d.split(':')[1]) + 42 for d in data if d.split(':')[0]]

            if len(data) == 0:
                print("No data to process")
                return False

            return True

        except Exception:
            print("The data is not in the correct format (sell:int, buy:int)")
            return False


class EventStream(DataStream):
    """Stream processor for system events.

    Tracks login, logout, and error events.
    """

    def __init__(self, stream_id: str) -> None:
        """Initialize an EventStream instance.

        Args:
            stream_id: Unique identifier for the event stream.
        """
        super().__init__(stream_id)
        self.type = 'System Events'
        self.__error = 0
        self.__event = 0
        self.__critical = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        """Process a batch of system events and count errors.

        Args:
            data_batch: List of event strings to process.

        Returns:
            String containing event count and error detection results.
        """
        data = self.filter_data(data_batch)

        for d in data:
            if d == 'error':
                self.__error += 1
            self.__event += 1

        stats = self.get_stats()
        return f"{stats['operation']} events, {stats['error']} error detected"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter events by type or criteria.

        Args:
            data_batch: List of events to filter.
            criteria: Optional list of event types to filter by.

        Returns:
            Filtered list of events.
        """
        result = []

        if criteria is None:
            [result.append(data) for data in data_batch
             if data == 'error' or data == 'login'
             or data == 'logout']
            return result

        else:
            crit = []
            [crit.append(c) for c in criteria
             if c == 'error' or c == 'login'
             or c == 'logout']

            for data in data_batch:
                if len(data.split(':')) == 1:
                    for c in crit:
                        if data == c:
                            result.append(data)
                            self.__critical += 1

            return result

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Retrieve statistics about processed events.

        Returns:
            Dictionary with data type, event count, error count,
            and critical events.
        """
        return {
            'data_type': 'Event data',
            'operation_type': 'events',
            'operation': self.__event,
            'critical': self.__critical,
            'error': self.__error
        }


class StreamProcessor:
    """Unified processor for multiple data streams.

    Manages and processes multiple stream types through a common interface.
    """

    def __init__(self, proc: List[Any]) -> None:
        """Initialize a StreamProcessor instance.

        Args:
            proc: List of DataStream instances to process.
        """
        self.__proc = proc

    def process_batch(self, data: List[str]) -> str:
        """Process a batch of data across all streams.

        Args:
            data: Batch of mixed data types to process.
        """
        for stream in self.__proc:
            stream.process_batch(data)
            stats = stream.get_stats()
            print(f"- {stats['data_type']}: {stats['operation']} " +
                  f"{stats['operation_type']} processed")

    def stream_filter(self, data: List[str], criteria: List[str]) -> str:
        """Apply filtering across all streams using specified criteria.

        Args:
            data: Batch of data to filter.
            criteria: List of filtering criteria to apply.
        """
        print("\nStream filtering active: High-priority data only")
        crit = []

        for stream in self.__proc:
            stream.filter_data(data, criteria)
            stats = stream.get_stats()

            if isinstance(stream, SensorStream) is True:
                if stats['critical'] > 0:
                    crit.append(f"{stats['critical']} critical sensor alerts")

            elif isinstance(stream, TransactionStream) is True:
                if stats['critical'] > 0:
                    crit.append(f"{stats['critical']} large transaction")

            else:
                if stats['critical'] > 0:
                    crit.append(f"{stats['critical']} critical event")

        result = "Filtered results: "

        for value in crit:
            if result == "Filtered results: ":
                result += value
            else:
                result += f", {value}"

        print(result)


def main() -> None:

    data_batch = ['temp:22.5', 'humidity:65', 'pressure:1013', 'buy:100',
                  'sell:150', 'buy:75', 'login', 'error', 'logout']

    sensor = SensorStream("SENSOR_001")
    transac = TransactionStream("TRANS_001")
    event = EventStream("EVENT_001")

    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")

    print("Initializing Sensor Stream...")
    print(f"Stream ID: {sensor._stream_id}, Type: {sensor.type}")
    print(f"Processing sensor batch: {sensor.filter_data(data_batch)}")
    result = sensor.process_batch(data_batch)
    print("Sensor analysis:", result)

    print("\nInitializing Transaction Stream...")
    print(f"Stream ID: {transac._stream_id}, Type: {transac.type}")
    print(f"Processing sensor batch: {transac.filter_data(data_batch)}")
    result = transac.process_batch(data_batch)
    print("Transaction analysis:", result)

    print("\nInitializing Event Stream...")
    print(f"Stream ID: {event._stream_id}, Type: {event.type}")
    print(f"Processing sensor batch: {event.filter_data(data_batch)}")
    result = event.process_batch(data_batch)
    print("Event analysis:", result)

    print("\n=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...\n")
    batch1 = ['temp:22.5', 'pressure:1013', 'buy:100',
              'sell:150', 'buy:75', 'login', 'error', 'buy:50', 'logout']
    criteria = ['temp', 'pressure', 100]
    proc = [SensorStream("SENSOR_002"),
            TransactionStream("TRANS_002"),
            EventStream("EVENT_002")]

    print("Batch 1 Results:")
    proc_stream = StreamProcessor(proc)
    proc_stream.process_batch(batch1)
    proc_stream.stream_filter(batch1, criteria)
    print("\nAll streams processed successfully. Nexus throughput optimal.")


if __name__ == '__main__':
    main()
