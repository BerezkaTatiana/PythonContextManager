import pytest

class EntryCounter:
    def __init__(self):
        self.count = 0

    def __enter__(self):
        self.count +=1
        return self.count

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

counter = EntryCounter()

with counter:
    pass

with counter:
    pass

print(counter.count)


def test_context_manager_enter_count():
    counter = EntryCounter()
    for i in range(3):
        with counter:
            pass

    assert counter.count == 3
