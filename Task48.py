import pytest
import threading


class LockManager:

    def __init__(self, lock, timeout=None):
        self.lock = lock
        self.timeout = timeout

    def __enter__(self):
        if self.timeout is None:
            acquired = self.lock.acquire()
        else:
            acquired = self.lock.acquire(timeout=self.timeout)

        if not acquired:
            raise TimeoutError("Could not acquire lock")

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.lock.release()


lock = threading.Lock()
with LockManager(lock):
    print("Critical section")

def test_lock_acquired():
    lock = threading.Lock()

    with LockManager(lock):
        assert lock.locked()

def test_lock_released_after_success():
    lock = threading.Lock()

    with LockManager(lock):
        pass

    assert not lock.locked()

def test_lock_released_after_exception():
    lock = threading.Lock()

    with pytest.raises(ValueError):
        with LockManager(lock):
            raise ValueError

    assert not lock.locked()

def test_lock_timeout():
    lock = threading.Lock()
    lock.acquire()

    with pytest.raises(TimeoutError):
        with LockManager(lock, timeout=1):
            pass

    assert lock.locked()

    lock.release()