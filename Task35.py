import time
import pytest

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.perf_counter() - self.start


with Timer() as timer:
    time.sleep(0.1)

print(timer.elapsed)

def test_timer_manager_success():
    with Timer() as timer:
        time.sleep(0.3)

    assert timer.elapsed >= 0.3

def test_timer_manager_exception():
    with pytest.raises(ValueError, match="Something went wrong"):
        with Timer() as timer:
            time.sleep(0.2)
            raise ValueError("Something went wrong")

    assert timer.elapsed >= 0.2