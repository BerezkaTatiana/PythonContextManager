from contextlib import contextmanager
import time
import pytest

@contextmanager
def measure_time(operation_name):
    try:
        start = time.perf_counter()
        yield
    finally:
        end = time.perf_counter()
        duration = end - start
        print(f"{operation_name}: {duration}")


with measure_time("API request"):
    time.sleep(0.1)

def test_measure_time_success(capsys):
    with measure_time("API request"):
        time.sleep(0.3)

    captured = capsys.readouterr()
    assert "API request:" in captured.out
    assert "0." in captured.out

def test_measure_time_exception(capsys):
    with pytest.raises(ValueError):
        with measure_time("API request"):
            time.sleep(0.3)
            raise ValueError

    captured = capsys.readouterr()
    assert "API request:" in captured.out
    assert "0." in captured.out