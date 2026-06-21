#!/usr/bin/python3

from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._storage: list[str] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._storage:
            raise IndexError("No data left to output.")

        extracted_data = self._storage.pop(0)
        current_rank = self._rank
        self._rank += 1

        return current_rank, extracted_data


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            return all(
                isinstance(x, (int, float)) and not isinstance(x, bool)
                for x in data
            )
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        if isinstance(data, list):
            self._storage.extend(str(x) for x in data)
        else:
            self._storage.append(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(x, str) for x in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        if isinstance(data, list):
            self._storage.extend(data)
        else:
            self._storage.append(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return all(
                isinstance(k, str) and isinstance(v, str)
                for k, v in data.items()
            )
        if isinstance(data, list):
            return all(
                isinstance(d, dict) and all(
                    isinstance(k, str) and isinstance(v, str)
                    for k, v in d.items()
                )
                for d in data
            )
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        if isinstance(data, list):
            self._storage.extend(": ".join(item.values()) for item in data)
        else:
            self._storage.append(": ".join(data.values()))


class DataStream:
    def __init__(self, proc: DataProcessor) -> None:
        self._proc = proc


    def register_processor(self, proc: DataProcessor) -> None:


    def process_stream(self, stream: list[Any]) -> None:
        list_processors: list[DataProcessor] = [
        NumericProcessor(),
        TextProcessor(),
        LogProcessor()
    ]

    for processor in list_processors:
        processed = False
        if processor.validate(stream):
            processor.ingest(stream)
            processed = True
            break
        if processed is not True:
            print(f"DataStream error - Can't process element in stream: {stream}")
    def print_processors_stats(self) -> None:



def main() -> None:
    print("=== Code Nexus - Data Processor ===")

    # --- NumericProcessor Tests ---
    print("Testing Numeric Processor...")
    num_processor = NumericProcessor()

    print(f"Trying to validate input '42': {num_processor.validate(42)}")
    print(f"Trying to validate input 'Hello': "
          f"{num_processor.validate('Hello')}")

    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num_processor.ingest("foo")  # type: ignore
    except Exception as e:
        print(f"Got exception: {e}")

    num_data: list[int | float] = [1, 2, 3, 4, 5]
    print(f"Processing data: {num_data}")
    num_processor.ingest(num_data)

    print("Extracting 3 values...")
    for _ in range(3):
        rank, val = num_processor.output()
        print(f"Numeric value {rank}: {val}")

    # --- TextProcessor Tests ---
    print("Testing Text Processor...")
    text_processor = TextProcessor()

    print(f"Trying to validate input '42': {text_processor.validate(42)}")

    text_data: list[str] = ['Hello', 'Nexus', 'World']
    print(f"Processing data: {text_data}")
    text_processor.ingest(text_data)

    print("Extracting 1 value...")
    for _ in range(1):
        rank, val = text_processor.output()
        print(f"Text value {rank}: {val}")

    # --- LogProcessor Tests ---
    print("Testing Log Processor...")
    log_processor = LogProcessor()

    print(f"Trying to validate input 'Hello': "
          f"{log_processor.validate('Hello')}")

    log_data: list[dict[str, str]] = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!'}
    ]
    print(f"Processing data: {log_data}")
    log_processor.ingest(log_data)

    print("Extracting 2 values...")
    for _ in range(2):
        rank, val = log_processor.output()
        print(f"Log entry {rank}: {val}")


if __name__ == "__main__":
    main()
