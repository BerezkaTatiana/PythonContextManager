import time
import pytest

class ExecutionTimeLimit:
    def __init__(self, limit):
        self.limit = limit

    def __enter__(self):
        self.start = time.perf_counter()

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.end = time.perf_counter()
        self.duration = self.end - self.start

        if exc_type is None and self.duration > self.limit:
            raise TimeoutError("Limit exceeded")

with ExecutionTimeLimit(0.1):
    time.sleep(0.2)


def test_execution_time_limit_success():
    with ExecutionTimeLimit(0.2):
        time.sleep(0.1)


def test_execution_exceeds_limit():
    with pytest.raises(TimeoutError):
        with ExecutionTimeLimit(0.1):
            time.sleep(0.2)

def test_original_exception_not_replaced():
    with pytest.raises(ValueError):
        with ExecutionTimeLimit(0.1):
            time.sleep(0.2)
            raise ValueError("Something went wrong")

